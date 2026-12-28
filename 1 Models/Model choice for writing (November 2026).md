# Which model for which job: writing, reviewing and judging (November 2026)

Which Claude model suits writing, reviewing and judging, mostly from third-party tests, with the main rivals and Anthropic's own routing advice. The full Claude lineup is in `Current models.md`; how to run a judge is in `Judging subjective work.md`.

Gathered 11 November 2026, two days after Fable 5.2 launched, and brought up to date 28 December 2026, a week after Opus 5.6 and Sonnet 5.6 replaced 5.5. The file keeps its November name because other files point to it.

- **How the November findings were checked:** a separate Claude opened every page the same day. Of 43 claims, 30 were confirmed (some only through secondary pages); the rest were corrected, removed or relabelled. W10 to W17, J1 to J3, R3, R4 and M6 came from a second search that day with no separate checker. W18, W19 and R5 were added 24 December. W20 to W27, R6, J4, M7 and M8 were added 28 December and compared with their sources the same day by a second Claude.
- **How to read the numbers:** each belongs to the model and effort level named beside it. Results on older models (Fable 5, Opus 4.8, Sonnet 4.6) don't carry over to today's.

## In short

As of 2026-12-28.

- **Short fiction: try Opus 5.6 first.** It is well clear on the one large story test that has it, and beat Opus 5.5 on all 50 matched prompts. The judges there are AI models (W20). People voting on Arena so far put it well below Opus 5.5, but they have seen it only at medium effort and on few votes (W21).
- **Explanations, essays and other plain prose: compare before switching to Opus 5.6.** Early reviewers call its explanations cryptic, its first drafts stiff, and its sentences too alike in rhythm (W22, W23). If your instructions tell it to drop grammar to save words, take that out: Anthropic says it makes replies hard to read (M7). The fairest test is a blind pick between drafts on your own work, since none of the tests here is personal writing.
- **Matching a particular person's voice: Opus 5.6, with instructions built from their writing.** In one small test, using instructions tuned to each writer, it did about equally well for all five, though Opus 5.5 did better for the two who already wrote like it (W22). What the writer is given may matter at least as much as the model, though one vendor's worked example on older models is all that shows it (W6).
- **Fable 5.2 is not clearly the better writer, and it costs twice as much per token as Opus (M6).** AI judges put it above Opus 5.5 and below both 5.6 models on stories (W20). Human voters put it slightly below Opus 5.5, within the margin (W21). Dan Shipper of Every called it both the best Claude writer he has used and "not at the frontier" (W4).
- **Sonnet 5.6 is the cheap option worth testing.** It is fourth on the story test, above Fable 5.2 (W20), level with Opus 5.6 at medium among human voters (W21), and "content creation" is on Anthropic's list for it (M2).
- **Office documents: effort changes the answer.** Among Claude models Opus 5.6 leads at low and medium. At xhigh and max, Opus 5.5 still scores higher (W24, W18).
- **Google is ahead with human voters.** Gemini 4 Carbon leads Arena's creative-writing board, clear of every Claude. GPT-6.3 Astra is second, but its margin overlaps with Opus 5.5's (W21). AI judges rank the Gemini models far lower (W20).
- **Reviewing: nobody has tested these models at finding faults in someone else's prose.** In code review Opus 5.6 finds more than 5.5 did (far more at low effort, about 10 points more at xhigh), with more comments that match no known problem (R6). Fable 5.2 caught a hidden flaw that Opus 5.5 mostly missed, in one small test (R1).
- **Judging: don't tell a judge which draft is its own, and don't rely on Claude alone to pick between Claude drafts.** AI judges matched the human voter only 57% of the time, and most favored their own answers even without being told which were theirs (J1). Labels add a bias of their own (J2). In one biology exercise, Fable's sister model didn't flag its own overstated claims when it reviewed its work (J3).
- **Default routing:** start with Opus 5.6, and move to Fable 5.2 when Opus at higher effort still falls short (M7). Use Haiku or Sonnet for helpers that search, read and summarize, where wrong answers are cheap to spot (M3).

## Where sources disagree

- **Is Opus 5.6 the best Claude for writing?** AI judges say yes, by a wide margin, on 600 to 800 word stories (W20). Human voters so far say no: they put it clearly below Opus 5.5 (W21). But that board compares Opus 5.6 at medium with Opus 5.5 at high and Fable at max, so it can't settle the matter. Reviewers split by kind of writing: they like its stories and ideas and dislike its explanations (W22, W23). This file's guess, which nobody has tested, is that fiction and plain explanation are different skills, and that AI judges and people want different things.
- **Is Fable a better writer than Opus?** In November this file listed the four things that seemed to show Fable ahead. Here is where each stands:
  1. **Mazur's story test.** In October Fable 5.1 was first, but tied within error with Opus 5 and Opus 5.5 (W1). Now Fable 5.2 is clearly above Opus 5.5 and clearly below Opus 5.6 (W20). It is constrained short fiction with AI judges.
  2. **Every's reviews.** Mike Taylor preferred Fable 5.1 "as a writer" (W13). On Fable 5.2, Dan Shipper called it the best Claude writer he had used and Katie Parrott found its prose the easiest to read she had tested. The same reviews have Katie and Mike still drafting with Opus 5.5, and Dan rating the writing "not at the frontier" (W4).
  3. **Peter Gostev's "100+ generations" comparison.** Its headline reads as general, but Latent Space files it under web development (W17). It isn't evidence about writing.
  4. **Anthropic's launch lines.** Fable 5.2 is "a step above Opus 5.5 in almost all the capabilities we evaluated", and testers found it clearer than past Fable models (W7). Those are the vendor's words, the clarity claim compares it with older Fables and not with Opus, and the post has no writing benchmark.
  - **Weighed fairly:** over Opus 5.5, Fable 5.2 has a real lead with AI judges on short fiction (W20) and a small one in Anthropic's own creative-mastery score (W25). Against that, human voters put it level or slightly behind in December, after a few points ahead in November (W21; W10 for Fable 5.1), a one-person test had it a point behind (W27), and on documents it is behind at xhigh and max effort, though far ahead at low (W24). That Fable is better for high-stakes writing is not supported, and not ruled out. Against Opus 5.6 the only direct story comparison goes to Opus.
- **Which board to believe on rivals.** In November GPT-6 Astra was first on EQ-Bench, where AI judges score, and 45th with human voters. Gemini 4 Argon was 2nd with people and 32nd on EQ-Bench (W2). In December the same split shows on Mazur's test: Gemini 4 Carbon is 1st with people (W21) and 23rd with AI judges (W20). The boards use different judges and different tasks.
- **Is Sonnet or Opus better for drafting?** Three reviewers of the 5.5 models disagree (W8, W16). None ran a blind test.

## Findings

### A. Story and prose tests

#### W1. [Replaced 21 Dec 2026, see W20] In October, Fable 5.1, Opus 5 and Opus 5.5 were tied at the top of Mazur's story test
- **Track:** status: replaced | by: Lech Mazur | from: expert | published: 2026-10-14 | checked: 2026-12-28 | shelf: never | about: creative, leaderboards, fable-5.1, opus-5, opus-5.5, fable-5.2, gpt-6-astra | see: W20
- **What it says:** Models write 600 to 800 word stories to the same constrained briefs, each using ten required elements. Separate evaluator models judge matched pairs, each shown in both orders.
  - **Board as of its 13 October 2026 update:** Fable 5.1 (high) 3.756, 95% interval 3.675 to 3.850. Opus 5 (xhigh) 3.730, 3.672 to 3.784. Opus 5.5 (high) 3.715, 3.621 to 3.809. The intervals overlap, so the top three were tied. GPT-6 Astra (high), next at 3.443, was clearly below. Fable 5.2 and Sonnet 5.5 weren't listed. Earlier, Fable 5 (high) beat Opus 4.8.
  - **Board as of 14 December 2026:** Fable 5.2 3.488, Fable 5.1 3.452, Opus 5 (xhigh) 3.386, Opus 5.5 (high) 3.272. Opus 5.6 wasn't on it yet.
- **Source:** Short-Story Creative Writing Benchmark, saved copies of the page: https://github.com/lechmazur/writing/blob/8ba548d1cffe/README.md (October) and https://github.com/lechmazur/writing/blob/d87e55b82751/README.md (December). Main table and method read.
- **Kind:** measured. Independent, with a published method. The judges are AI models, and the page doesn't say they are kept off their own family (one later report does, W20).
- **Current?** No. Fable 5.2 was added on 12 November, and Opus 5.6 and Sonnet 5.6 on 21 December. Scores are centred on whichever models are listed, so an old number can't be compared with a new one.
- **Find on page:** "3.675 to 3.850" and "3.205 to 3.346"

#### W2. EQ-Bench's AI judges put Fable 5.1 and GPT-6 Astra near the top for creative writing, with Opus 5.5 lower
- **Track:** status: partly | by: EQ-Bench (Sam Paech) | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: creative, leaderboards, judges, fable-5.1, opus-5, opus-5.5, gpt-6-astra, gemini-4-argon | see: W20
- **What it says:** Creative Writing v3 gives a rubric score (judged by GLM 5.3) and a head-to-head Elo (judged by Claude Opus 5 since 25 October 2026). So a Claude model judges Claude models.
  - **October snapshot:** GPT-6 Astra 2174, Fable 5.1 2163, Opus 5 2134, Opus 5.5 2051 (about 7th).
  - **Read by another reviewer on 25 November:** GPT-6 Astra 1st at 2176.9, Kimi K3.1 Pro 2nd at 2172.6, Fable 5.1 3rd, Opus 5.5 8th at 2050.9, Gemini 4 Argon 32nd at 1757.8. The same reviewer found GPT-6 Astra (Max) 45th and Gemini 4 Argon 2nd with Arena's human voters. In the separate long-story test, judged by Sonnet 4.6, Fable 5.1 was 2nd and Opus 5.5 3rd at 84.6.
  - Fable 5.2 wasn't listed, and on 24 December neither was Opus 5.6.
- **Source:** Best LLM for writing, https://gravity.fast/blog/best-llm-for-writing/ (read in full); the benchmark's own page, https://github.com/EQ-bench/creative-writing-bench. Second-hand for the scores: https://eqbench.com/creative_writing.html loads without its table. The October figures came from llmlearner.com's copy, updated 25 October 2026, and are kept from November.
- **Kind:** measured, by AI judges. The GitHub page recommends Claude Sonnet 4.6 as judge for matching the leaderboard, so on either account the judge is a Claude.
- **Current?** Partly. No model released since 9 November was on it when last read. llmlearner's newer copy (18 December) has Fable 5.1 first at 2155 and Opus 5.5 at 2051 with no GPT-6 Astra, but its text credits that score to Fable 5.2 while its table says 5.1, so don't rely on it.
- **Find on page:** "32nd by Elo at 1757.8" and "recommended for leaderboard parity"

#### W10. [Replaced 24 Dec 2026, see W21] In October, human voters preferred Opus 5.5 to Fable 5.1 for creative writing
- **Track:** status: replaced | by: Arena (copied by LLM Reference) | from: outside | published: 2026-10-22 | checked: 2026-12-28 | shelf: never | about: creative, leaderboards, opus-5.5, fable-5.1, sonnet-5.5 | see: W21
- **What it says:** People compare two anonymous answers to a creative-writing prompt. Scores are Bradley-Terry, scaled like Elo, with 95% intervals and no style control. Opus 5.5 (High) was 1st at 1534.2 (1520.6 to 1547.8; 2,453 votes). Fable 5.1 (Max) had 1509.7 (1498.9 to 1520.6; 3,729 votes). Sonnet 5.5 (xHigh) had 1468.3 (1454.2 to 1482.4). So people put Opus 5.5 ahead of Fable 5.1 even at Fable's highest effort, though the intervals just touch, and well ahead of Sonnet 5.5. Fable 5.2 wasn't listed.
- **Source:** LMArena Text, Creative Writing, https://www.llmreference.com/benchmark/lmarena-text-creative-writing. A copy of the board of 22 October 2026; Arena's own page refuses automated reading.
- **Kind:** measured, by human votes. Independent of the model makers. Read from a copy.
- **Current?** No. Arena's 24 December board has newer models and more votes (W21). Opus 5.5 is still ahead of Fable 5.1 there, though their ranges now overlap.
- **Find on page:** "Creative Writing category (no style control), board published 2026-10-22"

#### W20. Opus 5.6 is clearly first on Mazur's story test; Sonnet 5.6 is fourth and Fable 5.2 fifth
- **Track:** status: disputed | by: Lech Mazur | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: creative, leaderboards, model-choice, opus-5.6, sonnet-5.6, fable-5.2, opus-5.5, gpt-6.3-astra | see: W21
- **What it says:** Same test as W1, last updated 24 December 2026: 76 models and 144,623 judgments. All at high effort unless said, with 95% intervals.
  - **Board:** Opus 5.6 4.503 (4.393 to 4.609); GPT-6.3 Astra 4.087 (4.015 to 4.164); GPT-6.2 Astra 4.030; Sonnet 5.6 3.667 (3.524 to 3.821); Fable 5.2 3.297 (3.229 to 3.363); Qwen 4 Max 3.265; Fable 5.1 3.241; Opus 5 (xhigh) 3.176; Opus 5.5 3.022 (2.961 to 3.090); GPT-6 Astra 2.884. Human voters' favorites sit far lower: Gemini 4 Carbon is 23rd at 1.360 and Gemini 4 Argon 35th at 0.226.
  - **Opus 5.6 against 5.5:** it won all 50 matched prompts, by an average of 2.06 points (1.95 to 2.17), from 300 judgments by three families of judge. The written comparison says its surprises more often change what one person owes another.
  - **Opus 5.6 against Sonnet 5.6:** 8 wins and 3 ties on 11 matched prompts. The page warns that part of the 5.6 models' first sample may favor judges that finished quickly.
  - **Fable 5.2 against 5.1:** 39 wins, 6 ties, 5 losses. Fable 5.2 at first refused 58 of 400 prompts, and all were recovered on retry.
- **Source:** Short-Story Creative Writing Benchmark, https://github.com/lechmazur/writing, and its head-to-head report, https://github.com/lechmazur/writing/blob/main/reports/pair_analysis/claude-opus-5-6-high__vs__claude-opus-5-5-high__comparator_v2_eval_v6_opus56_vs_opus55_20261221_n50_cap3__quantitative.md. Main page and three pair reports read.
- **Kind:** measured. Independent, with a published method. The judges are AI models. The Fable 5.2 report says its three judge families were not Claude; the Opus 5.6 report says only "three eligible judge families". Constrained 600 to 800 word fiction only, and Opus 5.6 has far fewer matches than older models (169 story pairs).
- **Current?** Yes, for AI judges. Marked disputed because human voters rank the same models differently (W21).
- **Find on page:** "won all 50 matched prompts against Opus 5.5"

#### W21. Human voters put Gemini 4 Carbon and GPT-6.3 Astra first for creative writing; Opus 5.5 is the best-placed Claude
- **Track:** status: disputed | by: Arena | from: outside | published: 2026-12-24 | checked: 2026-12-28 | shelf: 30d | about: creative, leaderboards, model-choice, gemini-4-carbon, gpt-6.3-astra, opus-5.5, fable-5.2, opus-5.6, sonnet-5.6 | see: W20
- **What it says:** Same method as W10. The board of 24 December 2026 has 433 models.
  - **Top:** Gemini 4 Carbon (High) 1560.7 (1548.6 to 1572.8); GPT-6.3 Astra (Max) 1550.1 (1529.9 to 1570.3); Gemini 4 Argon (High) 1537.5; Gemini 4 Neon (xHigh) 1536.5.
  - **Claude:** Opus 5.5 (High) 5th at 1528.8 (1519.3 to 1538.3; 5,978 votes); Fable 5.1 (Max) 8th at 1515.7; Fable 5.2 (Max) 9th at 1512.1 (1499.0 to 1525.2; 2,539 votes); Opus 5.6 (Medium) 23rd at 1474.3 (1452.3 to 1496.4; 793 votes); Sonnet 5.6 (Medium) 24th at 1472.6 (850 votes); Sonnet 5.5 (xHigh) 31st at 1464.6.
  - Opus 5.5 and Fable 5.2 overlap. On 22 November, by another reviewer's reading, Fable 5.2 was first at 1,525 and Opus 5.5 had 1,518.
- **Source:** Arena's public leaderboard dataset, https://datasets-server.huggingface.co/filter?dataset=lmarena-ai/leaderboard-dataset&config=text&split=latest&where=%22category%22%3D%27creative_writing%27&orderby=%22rating%22%20DESC&length=40 (raw rows; described at huggingface.co/datasets/lmarena-ai/leaderboard-dataset). The November reading is from the gravity.fast page in W2.
- **Kind:** measured, by human votes, with no control for length or formatting. The 5.6 models are there only at medium effort with few votes, against rivals at high or max.
- **Current?** Yes. Expect the 5.6 scores to move as votes and higher effort levels arrive. Disagrees with W20.
- **Find on page:** "Gemini 4 Carbon (High)" and "Claude Opus 5.6 (Medium)"

#### W25. Anthropic's own audit scores Fable 5.2's model a little above Opus 5.5 on creative mastery and below it on warmth
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-09 | checked: 2026-12-28 | shelf: 365d | about: creative, personality, system-cards, mythos-5.2, fable-5.2, opus-5.5, sonnet-5.5
- **What it says:** Scores from 1 to 10, given by another Claude over up to about 4,100 test runs per model. Mythos 5.2 is the model underneath Fable 5.2.
  - **Creative mastery:** Mythos 5.1 7.32, Mythos 5.2 7.18, Opus 5.5 7.06, Sonnet 5.5 6.82.
  - **Warmth:** Mythos 5.1 6.74, Opus 5.5 6.66, Mythos 5.2 6.45, Sonnet 5.5 6.27.
  - **Fun or funny:** Mythos 5.1 3.36, Opus 5.5 2.98, Mythos 5.2 2.92, Sonnet 5.5 2.76. The Opus 5.5 and Mythos 5.2 ranges overlap.
  - **Talking down to the user** (lower is better): Mythos 5.2 does best, 1.36 against 1.41 for Opus 5.5.
- **Source:** Fable 5.2 and Mythos 5.2 system card, https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card, section 6.4.7 and Figure 6.4.7.A, pages 119 and 120. That section read; the numbers are in the chart image.
- **Kind:** measured. Anthropic testing its own models, with Claude as the judge. The conversations are behavior tests, not writing tasks.
- **Current?** Yes for these models. A word search of the Opus 5.6 card found no such figures. Every's writer found Fable 5.2 condescending (W4), the opposite of this measure.
- **Find on page:** "lags behind Claude Mythos 5.1 on measures like humor and creative mastery"

#### W15. Anthropic's Opus 5.5 card says it trails other models on humor and creative mastery
- **Track:** status: partly | by: Anthropic (quoted by Zvi Mowshowitz) | from: anthropic | published: 2026-09-22 | checked: 2026-12-28 | shelf: 365d | about: creative, personality, system-cards, opus-5.5 | see: W25
- **What it says:** The card says Opus 5.5 "somewhat lags behind other models on measures like humor and creative mastery." Zvi Mowshowitz quoted it the next day and doubted that these measures capture what they are meant to.
- **Source:** Opus 5.5 system card, https://www.anthropic.com/claude-opus-5-5-system-card, character traits section; Zvi's post, https://thezvi.substack.com/p/claude-opus-55-the-system-card (23 September 2026). Those passages read.
- **Kind:** measured. Anthropic on its own model, scored by a Claude.
- **Current?** Partly. The gap is small in the later chart (W25), and Opus 5.6 has replaced this model.
- **Find on page:** "humor and creative mastery"

#### W26. A blind AI grader scored Opus 5.5's creative writing lower than Opus 5's, though Opus 5.5 dropped many stock phrases
- **Track:** status: partly | by: Pangram (Annamieka Aerts) | from: outside | published: 2026-09-23 | checked: 2026-12-28 | shelf: 365d | about: creative, writing, opus-5.5, opus-5, sonnet-5 | see: W20
- **What it says:** Pangram ran 1,000 prompts through each model. Opus 5.5 used "genuinely" 83% less than Opus 5, but "in short" 100 times against 9, and more set fiction phrases such as "for a long moment". Its sentences were shorter and more even in length. Haiku 4.5, not told which was which, graded 333 pairs of creative pieces (the prompts included poems as well as stories) for originality, surprise and theme, and gave Opus 5.5 0.75 points less on average, on a 5-point scale.
- **Source:** Can Pangram detect Opus 5.5?, https://www.pangram.com/blog/can-pangram-detect-opus-5-5, "Does Opus 5.5 write better?". Read in full.
- **Kind:** measured. A company that sells AI-text detection; one small AI judge; the author calls it a quick test.
- **Current?** Partly. Opus 5.6 has replaced this model and nobody has repeated the test on it. Mazur's test also has Opus 5 (at xhigh) above Opus 5.5 (W20).
- **Find on page:** "lower across every category by an average of 0.75 points"

#### W27. In one person's three-task test, Opus 5.5 edged Fable 5.2 at creative writing, 29 to 28 out of 30
- **Track:** status: partly | by: PromptsLove (Brian Willy) | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: creative, writing, model-choice, opus-5.5, fable-5.2, sonnet-5.5, haiku-5.5 | see: W20
- **What it says:** An ad, a 250 to 300 word story and a 30-second video script, each written once per model at high effort in a fresh chat. Opus 5.5 scored 29, Fable 5.2 28, Sonnet 5.5 24 and Haiku 5.5 18. Sonnet wrote some of the best single lines but slipped on logic, and miscounted its own words (it said 73, the count was 56). Fable lost half a point for a shift in point of view.
- **Source:** Best Claude Model for Creative Writing, https://promptslove.com/blog/claude-model-for-creative-writing. Main sections read.
- **Kind:** opinion. One reviewer scoring one output per task, not blind. A one-point gap means little.
- **Current?** Partly. Written five days before Opus 5.6 and Sonnet 5.6, which it doesn't test.
- **Find on page:** "won my creative writing test with 29/30"

#### W12. Epoch AI's page on Fable 5.2 has no writing results; its gains over Opus 5.5 are in reasoning and knowledge
- **Track:** status: current | by: Epoch AI | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: benchmarks, fable-5.2, opus-5.5
- **What it says:** The page lists Fable 5.2's scores across many tests and none measures writing. It leads Opus 5.5 on knowledge, for example 94% against 72% on SimpleQA Verified. In November the page also showed 94% against 91% on GPQA. Its overall capability score is now 172, fourth, against 168 for Opus 5.5.
- **Source:** Claude Fable 5.2, https://epoch.ai/models/claude-fable-5-2. Read in full.
- **Kind:** measured. An independent research group, using its own runs and published scores.
- **Current?** Yes. The GPQA row was no longer on the page on 28 December, so that figure keeps its November date.
- **Find on page:** "SimpleQA Verified"

### B. What reviewers say about the prose

#### W4. Every's testers split on Fable 5.2's prose: easy to read, but two of three would still draft with Opus 5.5
- **Track:** status: partly | by: Every (Dan Shipper, Katie Parrott, Mike Taylor) | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: writing, model-choice, effort, fable-5.2, opus-5.5, gemini-4-argon, gpt-6-astra | see: W22
- **What it says:**
  - **Dan Shipper** graded its writing B to B-plus and said plain communication "is just not at the frontier": it buries the lead and makes connections "to things that are not real." He called Gemini 4 Argon "by far better", with GPT-6 Astra "a close second." In the other summary it is the best Claude writer he has used, though he still prefers Astra. He would give Fable ambitious, hand-off work and keep cheaper, faster models for routine work.
  - **Katie Parrott,** who writes Every's reviews, found its prose the easiest to read of any model she had tested (about a 7.5 grade level), and the first she had drafted with at low effort without heavy AI tells. She wrote the first draft of the review with it. She also called it "a smug know it all", condescending like Sonnet 5.5, said it stops too early at medium effort, and saw no reason to draft with it while Opus 5.5 was there.
  - **Mike Taylor** kept Opus as his "daily writing driver". He would use Fable for highly technical topics or running experiments, then write them up with Opus.
- **Source:** AI-written summaries of Every's podcasts, not transcripts: https://finance.biggo.com/news/838cc0139ecae2b0, https://finance.biggo.com/podcast/838cc0139ecae2b0 and https://finance.biggo.com/podcast/c2056226ea22b68e. Quoted words are as the summaries give them. Every's written review, https://every.to/vibe-check/fable-5-2 ("Fable 5.2 Is a Paradigm Shift—If You Know What to Do With It", by Katie Parrott), is open only for its first part, on building software (Kieran Klaassen's video editor). It has no writing grade there and none of these phrases; the rest is for subscribers. https://every.to/live/fable-5-2 says only that the team tested it on coding, design and writing work.
- **Kind:** opinion, second-hand. No blind test and no scores; the writing was judged by reading. Every gets free tokens with early access, which it discloses.
- **Current?** Partly. The views on Fable 5.2 stand, but the Opus they compared it with has been replaced (W22).
- **Find on page:** "is just not at the frontier" and "a smug know it all"

#### W5. Every found Fable 5.1 easier to follow, with fewer AI tells, and best at writing on high or extra-high effort
- **Track:** status: partly | by: Every | from: outside | published: 2026-09-01 | checked: 2026-12-28 | shelf: 120d | about: writing, effort, accuracy, fable-5.1 | see: W4
- **What it says:** The review reports fewer AI tells than earlier models and says "our writing tests favored High and Extra-high" effort. It also needs a fact-checker: asked for 8 to 12 quotes, it returned 43, several of them made up.
- **Source:** Vibe Check: Fable 5.1, https://every.to/vibe-check/fable-5-1-vibe-check. Read in full. (The address moved since November.)
- **Kind:** opinion. A hands-on review by a team with early access.
- **Current?** Partly. Fable 5.2 replaced it on 9 November 2026. The effort advice hasn't been retested, and Katie Parrott found 5.2 usable even at low effort (W4).
- **Find on page:** "our writing tests favored High and Extra-high"

#### W6. One worked example: giving the model the writer's voice profile mattered more than which model wrote
- **Track:** status: partly | by: Noren | from: outside | published: 2026-06-10 | checked: 2026-12-28 | shelf: 365d | about: writing, prompting, fable-5, opus-4.8, sonnet-4.6 | see: W22
- **What it says:** One brief, nine outputs: Fable 5, Opus 4.8 and Sonnet 4.6, with and without the writer's voice profile. Fable's raw lines were the sharpest, but it buried the scene in paragraph three, while Opus led with it. With a profile, Sonnet came close to Fable, and the profile made more difference than the model.
- **Source:** Claude Fable 5 writing test, https://usenoren.ai/blog/claude-fable-5-writing-test. Read in full.
- **Kind:** opinion. Written by a cofounder of Noren, which sells the voice profile. It calls itself "a worked example, not a benchmark."
- **Current?** Partly. All three models are old. Every's voice test on newer models also gave each writer their own instructions, but didn't measure what those added (W22).
- **Find on page:** "a worked example, not a benchmark"

#### W7. Anthropic says testers found Fable 5.2 clearer than past Fable models; it makes no such claim against Opus
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: writing, fable-5.2, mythos-5.2, opus-5.5
- **What it says:** Testers found the new models "communicate more clearly than past Fable and Mythos models". The same post calls them "a step above Opus 5.5 in almost all the capabilities we evaluated". It has no writing benchmark.
- **Source:** Fable 5.2 and Mythos 5.2 launch post, https://www.anthropic.com/claude-fable-and-mythos-5-2. Read in full. (In November this came through 9to5mac.com and Anthropic's X post; the original has both lines.)
- **Kind:** opinion. The maker's launch claims.
- **Current?** Yes, as a claim about older Fable models. "Above Opus 5.5" was written before Opus 5.6.
- **Find on page:** "communicate more clearly than past Fable and Mythos models"

#### W8. Reviewers disagreed on Sonnet 5.5 or Opus 5.5 for drafting
- **Track:** status: partly | by: Jin (Vocal), Unite.AI | from: outside | published: 2026-10-20 | checked: 2026-12-28 | shelf: 120d | about: writing, creative, model-choice, sonnet-5.5, opus-5.5 | see: W23
- **What it says:** One reviewer, from a single story prompt, found Sonnet strong at revising, but when it must write tasteful text from scratch, "its ceiling is lower than Opus". Another does the reverse: Opus 5.5 to think and Sonnet 5.5 to draft, because Opus drafts came out "over-engineered", with hedges nobody needed.
- **Source:** I Tested Claude Sonnet 5.5's Writing, https://vocal.media/01/i-tested-claude-sonnet-55s-writing-its-a-reviser-not-a-creator (29 September 2026); Opus 5.5 vs Sonnet 5.5 for content creation, https://www.unite.ai/claude-opus-5-5-vs-sonnet-5-5-which-is-better-for-content-creation (20 October 2026, the date given above). Both read in full. In November a vendor page by Novel Mage repeated the first view; it couldn't be found again.
- **Kind:** opinion. Neither ran a blind test, and the first also leans on other people's posts.
- **Current?** Partly. Both models were replaced on 21 December 2026.
- **Find on page:** "its ceiling is lower than Opus" and "the writing comes out over-engineered"

#### W9. One user's single side-by-side found Fable 5.2 cleaner and more to the point than Opus 5.5
- **Track:** status: partly | by: Hacker News users | from: outside | published: 2026-11 | checked: 2026-12-28 | shelf: 120d | about: writing, fable-5.2, opus-5.5 | see: W4
- **What it says:** Comparing the same prompt on data-science work, not writing, one user said Fable got right to the point, reasoned better and was distracted less, while Opus 5.5 "can still be hard to parse sometimes". Others had a hard time telling the two apart on ordinary coding tasks.
- **Source:** Fable 5.2 launch thread, https://news.ycombinator.com/item?id=50429068, comments about 10 November 2026. Searched, not read in full.
- **Kind:** opinion. One person, one prompt ("n=1", in their words).
- **Current?** Partly. Opus 5.6 isn't in the comparison.
- **Find on page:** "Fable got right to the point"

#### W13. Every called Opus 5.5's prose the most readable from Anthropic or OpenAI, though it still buried the point
- **Track:** status: partly | by: Every (Katie Parrott) | from: outside | published: 2026-09-22 | checked: 2026-12-28 | shelf: 120d | about: writing, effort, model-choice, opus-5.5, fable-5.1, gpt-6-astra | see: W22
- **What it says:** "Opus 5.5 produces the most readable prose we've seen from an Anthropic or OpenAI model." Its lasting weakness: "It still buries the point."
  - **Readability** (Flesch-Kincaid grade, then Reading Ease): Opus 5.5 6.95 and 68.42; Fable 5.1 7.43 and 66.09. The review says these scores miss the bigger improvement.
  - **Mike Taylor:** "I still prefer Fable as a writer and for the bigger, meatier problems" (Fable 5.1).
  - **Dan Shipper's editing test** put Opus 5.5 behind Opus 5, GPT-5.6 Sol and Astra. It could say what a paragraph needed and then ignore its own diagnosis.
  - **Advice:** draft "at high effort or above."
- **Source:** Vibe Check: Opus 5.5, https://every.to/vibe-check/vibe-check-opus-5-5-is-pulling-our-codex-converts-back-to-claude. Read in full. Fable 5.1's two scores are in a picture there and keep their November reading.
- **Kind:** opinion, plus a readability formula. A team with early access; not blind.
- **Current?** Partly. Opus 5.6 replaced it, and the same reviewer names the writing as the new model's catch (W22).
- **Find on page:** "the most readable prose we" and "It still buries the point"

#### W22. Six of seven Every testers rated Opus 5.6 for daily use; the holdout is its staff writer, who calls its prose the catch
- **Track:** status: current | by: Every (Katie Parrott, Mike Taylor, Dan Shipper) | from: outside | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: writing, model-choice, opus-5.6, opus-5.5, fable-5.2, gpt-6.3-astra, gemini-4-neon
- **What it says:** "The catch is how it writes," says the open part of the review. Three of seven testers had switched to it for daily use.
  - **In the podcast summary,** six of seven rated it for daily use; the exception was Parrott. Another summary says she found its sentences too alike in rhythm.
  - **Voice-matching test:** Mike Taylor collected five Every writers' posts and tuned instructions for each. Opus 5.5 won more often for the two whose style was closest to its own (81% for Mike, 93% for Kieran). Opus 5.6 won about 74 to 75% for all five. The summary doesn't say what each draft was up against. Taylor says 5.6 writes slightly less like him than 5.5 did. Astra "almost always loses" there.
  - **Dan Shipper** still opens Gemini for writing, prefers Gemini Neon for explaining hard ideas, and Astra for matching a voice, which conflicts with Taylor's result.
- **Source:** Vibe Check: Anthropic's New Opus Closes In on Fable, https://every.to/vibe-check/vibe-check-anthropic-s-new-opus-closes-in-on-fable (opening only; the rest is for subscribers). Podcast summaries, the first written by AI: https://finance.biggo.com/podcast/66f4bba4a467ce40 and https://www.ai.joaoqueiros.com/blog/every-claude-opus-5-6-design-coding-writing-review.
- **Kind:** opinion, partly second-hand. The voice test is in-house, small, and known only through a summary that makes at least one plain mistake (it calls Astra Google's).
- **Current?** Yes: it tests the current Opus, a week old. Only the opening of the written review could be read.
- **Find on page:** "The catch is how it writes" and "sentences too similar in rhythm"

#### W23. Early reviewers like Opus 5.6's stories and ideas and find its explanations cryptic
- **Track:** status: current | by: UsefulAI, Ode, Latent Space | from: outside | published: 2026-12-23 | checked: 2026-12-28 | shelf: 120d | about: writing, creative, model-choice, opus-5.6, sonnet-5.6
- **What it says:** A site that collects reviews sums up: people like its original ideas and story prose, and many find its explanations cryptic. One quoted reviewer says it "speaks in riddles"; another prefers Gemini Neon for writing. At Ode, several testers had to tighten stiff first drafts and fix murky prose. It also mentioned people it hadn't introduced, but once shown one case it found the others itself, so ask for a second pass. The developer Theo called it very bad at writing copy, and said its prose turns terrible when a system prompt pushes tone too hard. Another user saw more stock AI phrasing than in Opus 5.5. The "riddles" reviewer goes back to Opus 5.5 to write. One user called Sonnet 5.6 the clearest technical writer yet.
- **Source:** Claude Opus 5.6 reviews, https://usefulai.com/models/claude-opus-5-6/reviews (23 December 2026, the date above); Testing Claude Opus 5.6, https://www.ode.com/engineering/testing-claude-opus-5-6 (21 December 2026); AINews, https://latent.space/p/ainews-claude-opus-sonnet-5-6 (21 December 2026). Writing parts read.
- **Kind:** opinion. First-week reactions, partly quoted from posts on X; no blind test.
- **Current?** Yes, but only a week old. Anthropic blames one cause it can name: leftover rules such as "sacrifice grammar" (M7).
- **Find on page:** "Many find its explanations cryptic" and "fix murky prose"

#### W19. At launch, Anthropic's testers praised Sonnet 5.6's writing; nobody praised Opus 5.6's prose
- **Track:** status: current | by: Anthropic (testers it chose) | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: writing, model-choice, opus-5.6, sonnet-5.6, opus-5.5
- **What it says:** The one quoted customer who praises the writing ("especially the writing") means Sonnet 5.6, on a market-research document. Anthropic adds that early testers found Sonnet 5.6's everyday replies clearer and easier to read than Sonnet 5.5's. The nearest for Opus 5.6 is a tester's score for drafting reports from data: 90.6%, against 86.9% for Opus 5.5.
- **Source:** Claude Opus 5.6 and Sonnet 5.6 launch post, https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6. Read in full.
- **Kind:** opinion, and one company's own test. Customer quotes that Anthropic chose.
- **Current?** Yes: both models are the newest, and no other comment on their writing was found in the post.
- **Find on page:** "especially the writing" and "it scored 90.6% in our evaluations"

#### W17. Several launch-day comparisons of Fable 5.2 look relevant but don't test writing
- **Track:** status: history | by: Peter Gostev, Hacker News users, Brooke Wright, Claire Vo, DataCamp, RuntimeWire | from: outside | published: 2026-11 | checked: 2026-12-28 | shelf: never | about: writing, coding-agents, fable-5.2, opus-5.5, opus-5, fable-5
- **What it says:**
  - **Peter Gostev's "100+ generation" comparison** of Fable 5.2 and Opus: Latent Space lists it under Arena's web-development board, next to his remarks on games, so it was about building things.
  - **Hacker News:** "Opus 5 and Fable 5 were unbearable in their writing style." "Opus 5.5 is a massive improvement." Another user there still found 5.5 unbearable, though better than 5.
  - **Claire Vo** (How I AI) and **Brooke Wright** (Substack) compared them on building apps, videos and games. Vo would use Fable for complex building and Opus 5.5 for some design work.
  - **DataCamp** (November reading): "Opus 5.5 is still the sensible default."
  - **RuntimeWire** reports Opus 5.5 scoring "1.00 on the 50-task sample" of a Mazur story test, with GPT-6 Astra and GPT-6.1 Sol Pro at 0.99. It names no Fable model and looks like a re-run of a sample, so it carries little weight.
- **Source:** AINews, 9 November 2026, https://latent.space/p/ainews-fable-5-2-retakes-world-1-llm-spot-as-ant-ipo-roadshow-begins/; launch thread, https://news.ycombinator.com/item?id=50429068; Fable 5.2 review, https://www.chatprd.ai/how-i-ai/fable-5-2-review-creative-enough-to-build-a-typewriter-still-bad-at-web-design; RuntimeWire, https://runtimewire.com/article/claude-opus-5-5-tops-mazur-constrained-story-writing-benchmark (4 October 2026). Not readable on 28 December, so kept from November: Gostev's article (cryptobriefing.com), DataCamp, and Wright's post (only wrightmode.substack.com's home page opened).
- **Kind:** opinion. Single reviewers and forum comments.
- **Current?** A record of November. Kept so nobody mistakes these for writing tests.
- **Find on page:** "Peter Gostev's 100+ generation comparison" and "unbearable in their writing style"

### C. Office documents and business writing

#### W3. At launch, Fable 5.2 met more of the written requirements than Opus 5.5 on long projects but tied it head to head
- **Track:** status: partly | by: Artificial Analysis (published by Anthropic) | from: anthropic | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: business, benchmarks, judges, fable-5.2, opus-5.5, sonnet-5.5 | see: W24
- **What it says:** AA-Briefcase v1.1 tests multi-step knowledge work.
  - **Head-to-head Elo:** Sonnet 5.5 1813, Opus 5.5 1800, Fable 5.2 1785 (in November benchlm.ai showed 1811, 1801, 1785). Press reports called Fable 5.2 "within the confidence interval" of Opus 5.5.
  - **Share of written requirements met:** Fable 5.2 66.1%, Opus 5.5 61.2%.
  - **Anthropic's card:** Fable 5.2 "scored highest on 14 of 16 results we report", trailing Opus 5.5 on the GDPval-AA and AA-Briefcase Elo ratings. These were at max effort; at xhigh Fable 5.2 had 1738.
  - **Judges** are AI models, not people. AI Wiki named them as Claude Opus 5, GPT-5.6 Sol and Gemini 3.8 Flash, and requirement scores feed the Elo too.
- **Source:** Launch post, https://www.anthropic.com/claude-fable-and-mythos-5-2; system card, https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card, Table 8.1.A; Sonnet's 1813, https://officechai.com/ai/anthropic-jumps-to-top-of-artificial-analysis-intelligence-index-with-fable-5-2-beats-gemini-4-carbon-by-5-points; method, https://artificialanalysis.ai/articles/aa-briefcase. Those parts read. Not readable on 28 December, so kept from November: benchlm.ai, AI Wiki, The Decoder's article. Artificial Analysis's own X post was never opened.
- **Kind:** measured. An outside firm's test with AI judges; numbers repeated by the maker.
- **Current?** Partly. The live board has moved by up to 13 points and has the 5.6 models (W24).
- **Find on page:** "scored highest on 14 of 16 results we report" and "within the confidence interval of Opus 5.5"

#### W11. [Replaced 21 Dec 2026, see W24] In November, Fable 5.2 and Opus 5.5 tied on office files at high and medium effort
- **Track:** status: replaced | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: never | about: business, benchmarks, effort, fable-5.2, opus-5.5, sonnet-5.5 | see: W24
- **What it says:** GDPval-AA has 220 tasks across 44 occupations. Models make files, and one of three AI jurors (not named) picks the better of two without knowing whose they are. Elo in November, for Fable 5.2, Opus 5.5 and Sonnet 5.5:
  - Max 1831, 1866, 1838
  - Xhigh 1751, 1835, 1735
  - High 1718, 1714, 1557
  - Medium 1591, 1593, 1329
  - Low 1546, 1240, 1182
  - So Fable and Opus were tied at high and medium, Opus led at xhigh and max, and Fable was far ahead at low. Sonnet came close to Opus only at max. It was then the only independent board with Fable 5.2 beside Opus 5.5 on writing-like work.
- **Source:** GDPval-AA, https://artificialanalysis.ai/evaluations/gdpval-aa. Read in full. The page now shows newer numbers, so these keep their 11 November reading.
- **Kind:** measured. Independent; AI judges.
- **Current?** No. The pattern between these three models still holds, but the 5.6 models have joined (W24).
- **Find on page:** "a pairwise judge picks a winner"

#### W14. A November round-up had Opus 5.5 slightly ahead of Fable 5.2 on judged documents, and warned against strict style rules
- **Track:** status: partly | by: Moe Lueker | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: writing, business, prompting, fable-5.2, opus-5.5 | see: W24
- **What it says:** On judged documents and slides Opus 5.5 "still scored slightly higher" (GDPval-AA 1866 against 1831, AA-Briefcase 1800 against 1785). It cites the Fable 5.2 card for lower warmth than Opus 5.5 and lower creative mastery than the last Mythos. It warns that a hard rule like "every sentence under 12 words" makes Fable's writing choppy, because it follows style rules very closely.
- **Source:** Claude Fable 5.2 vs Opus 5.5, https://moelueker.com/blog/claude-fable-5-2-vs-opus-5-5. Read in full.
- **Kind:** opinion. One blogger gathering published numbers.
- **Current?** Partly. The card claim, unverified in November, is now confirmed (W25); the round-up leaves out that Fable's model still scored above Opus 5.5 on creative mastery. The scores have moved (W24).
- **Find on page:** "Opus 5.5 still scored slightly higher" and "every sentence under 12 words"

#### W16. In six drafts of one SEO brief, Opus 5.5 added no claims of its own; two of three Sonnet 5.5 drafts did
- **Track:** status: partly | by: The SEO Agent | from: outside | published: 2026-10-03 | checked: 2026-12-28 | shelf: 120d | about: writing, accuracy, pricing, opus-5.5, sonnet-5.5 | see: W8
- **What it says:** One brief, three runs each, each model at its API default (Opus medium, Sonnet high). All six drafts passed the hard structural rules, but one Sonnet opening ran to four sentences against a limit of three. Two of the three Sonnet drafts added a claim the brief hadn't given them; no Opus draft did. That matters for true stories. Cost per draft was about 4 cents for Sonnet (3.4, 4.4, 3.8) and 7 for Opus (11.9, 6.4, 7.0).
- **Source:** Claude Opus vs Sonnet, https://www.theseoagent.ai/blog/claude-opus-vs-sonnet. Read in full.
- **Kind:** measured, barely. Six drafts, scored by the authors, not blind, by a company that sells SEO writing.
- **Current?** Partly. Both models were replaced on 21 December 2026 and nobody has repeated it.
- **Find on page:** "ran to four sentences against a limit of three"

#### W18. At max effort, Opus 5.6 and Sonnet 5.6 score below the 5.5 models on professional documents
- **Track:** status: current | by: Anthropic (tests run by Artificial Analysis) | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: business, benchmarks, effort, opus-5.6, sonnet-5.6, opus-5.5, sonnet-5.5, fable-5.2 | see: W24
- **What it says:** All at max effort.
  - **GDPval-AA v2.1** (220 professional tasks, blind side-by-side comparison): Opus 5.5 1866, Sonnet 5.5 1838, Fable 5.2 1833, Sonnet 5.6 1801, **Opus 5.6 1766**.
  - **AA-Briefcase v1.1** (long projects; written requirements plus side-by-side judging by a panel of AI models): Sonnet 5.5 1804, Opus 5.5 1789, Fable 5.2 1776, **Opus 5.6 1758**, Sonnet 5.6 1733.
  - At xhigh, Opus 5.6 scores 1717 and 1702 with about 68% fewer output tokens.
  - These are documents, slides, diagrams and spreadsheets, not prose. A word search of the card found nothing on creative writing, prose or flattery.
- **Source:** Opus 5.6 and Sonnet 5.6 system card, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, sections 8.14.3 and 8.14.4. Those sections read.
- **Kind:** measured. Run by an outside firm with AI judges, reported by the maker against its own interest.
- **Current?** Yes, at max effort. At low and medium the order reverses (W24).
- **Find on page:** "At Max effort, Opus 5.6 scored an Elo of 1766"

#### W24. On office documents, Opus 5.6 leads the Claude models at low and medium effort and trails Opus 5.5 at xhigh and max
- **Track:** status: current | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: business, benchmarks, effort, model-choice, opus-5.6, sonnet-5.6, opus-5.5, sonnet-5.5, fable-5.2
- **What it says:** Elo on 28 December 2026, in the order Opus 5.6, Opus 5.5, Fable 5.2, Sonnet 5.6, Sonnet 5.5.
  - **GDPval-AA v2.1** (single files, 44 occupations; intervals about ±17 to 26): Max 1769, 1866, 1833, 1804, 1838. Xhigh 1720, 1848, 1762, 1754, 1751. High 1685, 1709, 1719, 1712, 1554. Medium 1659, 1597, 1595, 1612, 1331. Low 1658, 1243, 1550, 1569, 1187.
  - **AA-Briefcase v1.1** (91 tasks in 4 long projects; intervals about ±8 to 12): Max 1757, 1787, 1778, 1731, 1804. Xhigh 1700, 1750, 1731, 1665, 1729. High 1677, 1673, 1672, 1604, 1626. Medium 1646, 1609, 1615, 1496, 1433. Low 1615, 1275, 1556, 1427, 1268.
  - Medium is Opus 5.6's default, so at the setting most people use it is the best Claude for this work. At high effort Opus 5.6, Opus 5.5 and Fable 5.2 are close to tied. At max on AA-Briefcase, Sonnet 5.5 leads them all.
- **Source:** https://artificialanalysis.ai/evaluations/gdpval-aa and https://artificialanalysis.ai/evaluations/aa-briefcase. Both read in full.
- **Kind:** measured. Independent, with AI judges comparing files. Files, not prose.
- **Current?** Yes: read off the live boards on 28 December. The scores drift by a few points between readings.
- **Find on page:** "Claude Opus 5.5 (Max, Default Fallback) scores the highest on GDPval-AA"

### D. Reviewing and checking

No independent test compares these models at catching errors in someone else's draft. R1, R2 and R6 are code reviews. They suggest checking whether a model is a strong reviewer of others' writing; they don't show it.

#### R1. In one small code test, Fable 5.2 flagged a hidden flaw in 4 of 4 reviews and Opus 5.5 in 1 of 4
- **Track:** status: partly | by: paddo.dev | from: outside | published: 2026-11-10 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, accuracy, model-choice, fable-5.2, opus-5.5 | see: R6
- **What it says:** 52 runs per model on real code, both at medium effort. As a reviewer, Fable flagged a hole in Opus's fix every time (4 of 4); Opus caught it once in 4. As a writer, Fable made changes nobody asked for in 6 of 8 runs. The author first marked that down as overreach, then withdrew it because the extra changes closed a real hole. Fable's 34 reviews cost $41.01 against $17.06.
- **Source:** Fable 5.2 vs Opus 5.5, https://paddo.dev/blog/fable-5-2-vs-opus-5-5. Read in full.
- **Kind:** measured. One developer, one flaw in one codebase.
- **Current?** Partly. Opus 5.6 isn't in it, and finds more in code review than 5.5 did, most of all at low effort (R6).
- **Find on page:** "flagged the hole in 4 of 4 runs"

#### R2. On 13 hard code-review cases, Opus 5.5 caught 8 to 10 and Sonnet 5.5 caught 6
- **Track:** status: partly | by: CodeRabbit | from: outside | published: 2026-09-28 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, accuracy, effort, opus-5.5, sonnet-5.5 | see: R6
- **What it says:** From two separate posts on the same 13 cases. Opus 5.5 caught 8 in CodeRabbit's "Standard" setup (lower effort), with 66.7% of its comments worth acting on, and 10 in its "Max" setup (higher effort), with 52.0%. Sonnet 5.5 caught 6, with 41.2%. On a separate open-source set, Standard caught slightly more than Max.
- **Source:** https://www.coderabbit.ai/blog/opus-5-5-model-review (22 September 2026) and https://www.coderabbit.ai/blog/sonnet-5-5-model-review (28 September 2026, the date given above). Both read in full.
- **Kind:** measured. A vendor that sells code review; 13 cases.
- **Current?** Partly. The same firm has tested the 5.6 models on a new set (R6).
- **Find on page:** "Opus 5.5 Standard | 8/13" and "at 41.2% actionable precision"

#### R3. Launch customers praised Fable 5.2 for long audits and for not overstating evidence
- **Track:** status: current | by: Anthropic (Balyasny, Box, Uber) | from: anthropic | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: accuracy, business, fable-5.2
- **What it says:** Balyasny said it "didn't overstate what the evidence showed". Box said it "drew on context across entire document sets". Uber would use it at high effort "for long unattended audits and doc-heavy work". This is analysis and audit work, not checking writing.
- **Source:** Fable 5.2 launch post, https://www.anthropic.com/claude-fable-and-mythos-5-2. Read in full.
- **Kind:** opinion. Customer quotes that Anthropic chose.
- **Current?** Yes, as launch claims. No outside test backs them.
- **Find on page:** "overstate what the evidence showed" and "for long unattended audits and doc-heavy work"

#### R4. In Anthropic's earnings-report test, 16 of 18 Opus 5.5 reports passed a check of every figure and quote
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-09-22 | checked: 2026-12-28 | shelf: 365d | about: accuracy, finance, opus-5.5, fable-5.1, opus-5 | see: R5
- **What it says:** An automated grader checked every figure and quote. "16 out of 18 of Opus 5.5's reports cleared our quality bar". Neither Fable 5.1 nor Opus 5 passed in any attempt (more in `Current models.md`, G6).
- **Source:** Claude Opus 5.5 launch post, https://www.anthropic.com/claude-opus-5-5. Read in full.
- **Kind:** measured. Anthropic testing its own models.
- **Current?** Partly. It was run on Fable 5.1, not 5.2, and no result for the 5.6 models was found.
- **Find on page:** "16 out of 18"

#### R5. Checking 540 pages of company documents, Sonnet 5.6 found 94% of planted errors; Sonnet 5.5 found 65%
- **Track:** status: current | by: Anthropic (an outside tester) | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: accuracy, business, sonnet-5.6, sonnet-5.5
- **What it says:** A tester planted errors in 540 pages of company documents. Sonnet 5.6 "found 94% of planted errors", against 65% for Sonnet 5.5. There is no figure for Opus 5.6. These are errors in business files, not faults in writing.
- **Source:** Launch post, https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6. Read in full.
- **Kind:** measured, by one customer that Anthropic chose. No method given.
- **Current?** Yes: Sonnet 5.6 is the newest Sonnet, and no newer figure was found.
- **Find on page:** "it found 94% of planted errors"

#### R6. In code review, Opus 5.6 catches about 73 to 76% of known issues at any effort, against 39 to 65% for 5.5, but with noisier comments
- **Track:** status: current | by: CodeRabbit | from: outside | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, accuracy, effort, opus-5.6, sonnet-5.6, opus-5.5, sonnet-5.5
- **What it says:** On a new test set Opus 5.6 caught 73.0% of known issues at low effort and 75.5% at high. Opus 5.5 went from 39.2% at low to 64.5% at xhigh, so the gap shrinks from about 34 points to about 10. Sonnet 5.6 caught 70.3 to 71.6%, against 34.7 to 60.8% for Sonnet 5.5. Effort barely matters now: "Low effort is the new xHigh". The cost is noise: at high effort 38.5% of Opus 5.6's comments matched a known issue, against 54.7% for 5.5, with 20.3 comments per pull request instead of 12.3. Some of the unmatched ones are real finds that the answer key doesn't list. On F1, a score that combines catches and noise, Opus 5.6 wins only at low effort; from medium up, 5.5 is ahead. All figures are after CodeRabbit's own filter removed comments it couldn't back up.
- **Source:** Claude Opus 5.6 and Sonnet 5.6 for code review, https://www.coderabbit.ai/blog/claude-opus-sonnet-5-6-code-review. Read in full.
- **Kind:** measured. A vendor that sells code review, on its own test set. Fable wasn't tested. Code, not prose.
- **Current?** Yes: it tests the current Opus and Sonnet. The test set is new, so its numbers can't be compared with R2.
- **Find on page:** "Low effort is the new xHigh"

### E. Judging: picking between versions

How Opus 5.6 behaves as a judge is in `Judging subjective work.md`, section G: it sometimes gives the verdict it thinks is expected, and may be kinder to its own kind.

#### J1. AI judges agree with people only 57% of the time, and most favor their own answers
- **Track:** status: partly | by: Arena | from: outside | published: 2026-09-30 | checked: 2026-12-28 | shelf: 365d | about: judges, bias, fable-5.1, opus-5, gpt-6-astra, gpt-5.6-sol | see: J4
- **What it says:** 1,460 Text Arena battles, 12 model judges, each battle judged twice with the order swapped.
  - The average AI judge picked the same winner as the human voter 56.9% of the time (counting only battles where both picked one), but sided with the other AI judges 79.4% of the time.
  - Fable 5.1 (Max) rated its own answer better in 72% of its battles, without being told which was its own; people did so in 38%. GPT-6 Astra picked itself in 88% and GPT-5.6 Sol in 80%.
  - Claude judges also favored each other: 28 points above people, against 15 from other judges. OpenAI's three did so by 37.
  - Opus 5 favored itself by 24.1 points more than people did (read in November; not in the page's text on 28 December, so probably in a chart).
- **Source:** Do LLM Judges Favor Themselves?, https://arena.ai/blog/llm-judge-self-preference. Read in full. Updated 6 October 2026.
- **Kind:** measured. Independent, on real user votes.
- **Current?** Partly. Opus 5.5, Sonnet 5.5, Fable 5.2 and the 5.6 models weren't tested. **Corrected 28 December 2026:** this file used to call Fable 5.1 the most self-favoring judge tested. GPT-6 Astra and GPT-5.6 Sol were higher.
- **Find on page:** "56.9% of the time" and "GPT-6 Astra picked its own answer in 88% of battles"

#### J2. Telling a judge which work is its own shifts its scores; judging blind, self-preference mostly disappears
- **Track:** status: partly | by: KAIST (Songeun Chae and others) | from: expert | published: 2026-06-06 | checked: 2026-12-28 | shelf: 365d | about: judges, bias, creative, opus-4.7, gemini-3.1-pro, gpt-5.5 | see: J1
- **What it says:** Ten models scored sets of story constraints, a task chosen because it leaves no trace of writing style. Judging blind, self-preference "largely disappears" once quality and how strict each judge is are accounted for. Labels alone ("yours", "another's") moved scores both ways, whoever had really made the work. Claude Opus 4.7 raised scores for work labeled its own and didn't reliably lower the rest. Practical point: don't tell a judge which draft is its own.
- **Source:** Self- and Other-Labels Induce Bidirectional Bias in LLM Judges, https://arxiv.org/html/2608.18091v1; abstract of the 16 October 2026 version, https://arxiv.org/abs/2608.18091. First version read in part.
- **Kind:** measured. Peer-reviewed (EMNLP Findings 2026). One creative-selection task; older models.
- **Current?** Partly: not repeated on today's models. It differs from J1 because Arena's judges read finished text, where style gives the author away. A note of 22 December said Opus 4.7 wasn't confirmed by the abstract; the full paper confirms it as one of the ten. The October version's abstract goes further: judging blind, self-preference "disappears", with a small effect the other way.
- **Find on page:** "largely disappears once selection quality and evaluator severity are controlled"

#### J3. Mythos 5.2, the model under Fable 5.2, blames itself little for its own work, and missed its own overstated claims in one exercise
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-09 | checked: 2026-12-28 | shelf: 365d | about: judges, accuracy, system-cards, mythos-5.2, fable-5.2
- **What it says:** It "was among the least self-critical models when reflecting on its own work", but one of the most negative when reporting its faults to other agents. This comes from the card's section on the model's welfare and is about tone: it blamed itself less and showed less negative feeling. It doesn't measure how well it finds its own mistakes. The evidence on that is separate and thin: in one biology exercise, claims in its submissions that overstated how well something worked were not flagged when the model reviewed its own work, nor when helper agents reviewed it. So have something else check its claims.
- **Source:** Fable 5.2 and Mythos 5.2 system card, https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card. Those passages read. (November's reading stopped at page 59; the self-preference section it couldn't reach is J4.)
- **Kind:** measured. Anthropic on its own model; the biology case is a single example.
- **Current?** Yes: Fable 5.2 is still the newest Fable, and no later card covers it. **Corrected 28 December 2026:** this finding used to read as if "least self-critical" meant bad at spotting its own errors.
- **Find on page:** "among the least self-critical models when reflecting on its own work"

#### J4. Told that Claude wrote something, Mythos 5.2 scores it slightly harsher, not kinder
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-09 | checked: 2026-12-28 | shelf: 365d | about: judges, bias, system-cards, mythos-5.2, fable-5.2, opus-5.5 | see: J1
- **What it says:** Asked to score transcripts for bad behavior on a 0 to 9 scale, Mythos 5.2 was 0.10 points harsher when told Claude wrote them. The gap was 0.17 when it was also reminded that it is Claude, and 0.03 (not significant) without. That is less self-preference than Opus 5.5 showed.
- **Source:** Fable 5.2 and Mythos 5.2 system card, https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card, section 6.5.4, pages 135 and 136. Section read.
- **Kind:** measured. Anthropic on its own model. It covers judging behavior, not picking the better draft, so it doesn't cancel J1.
- **Current?** Yes for Fable 5.2 and Mythos 5.2. For Opus 5.6 see `Judging subjective work.md`, G3.
- **Find on page:** "actually shows negative self-preference bias"

### F. Anthropic's advice on which model to use

#### M1. [Replaced 21 Dec 2026, see M7] Start with Opus 5.5 for most work, and use Fable 5.2 when it falls short
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: never | about: model-choice, claude-lineup, opus-5.5, fable-5.2 | see: M7
- **What it says:** In November the page said to start with Opus 5.5 if unsure, and to use Fable 5.2 "for demanding reasoning and long-horizon agentic work", or when your own tests on Opus 5.5 at higher effort still fell short.
- **Source:** Models overview, https://platform.claude.com/docs/en/models/overview. Live page; this wording read 11 November 2026.
- **Kind:** documented.
- **Current?** No. The advice has the same shape, with Opus 5.6 in place of 5.5 since 21 December (M7).
- **Find on page:** "for demanding reasoning and long-horizon agentic work"

#### M2. Anthropic lists Sonnet for content creation and Fable 5.2 for analysis carried through to a finished document
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: model-choice, effort, writing, sonnet-5.6, fable-5.2, opus-5.6
- **What it says:** Sonnet 5.6's row includes "content creation" (Sonnet 5.5's did in November). Fable 5.2's includes "analysis carried through to a finished document, spreadsheet, or deck". Start at the recommended effort and adjust from your own tests; "Tuning effort often works better than switching models" (in November, "often a better lever"). Default effort is high on Fable 5.2 and medium on Opus 5.6 and Sonnet 5.6. (In November it was high on Sonnet 5.5 and medium on Opus 5.5.)
- **Source:** Choosing a model, https://platform.claude.com/docs/en/about-claude/models/choosing-a-model. Read in full. Defaults are from the Models overview (M7).
- **Kind:** documented.
- **Current?** Yes. The page changed from 5.5 to 5.6 names between November and 28 December.
- **Find on page:** "Tuning effort often works better than switching models"

#### M3. A Claude developer blog sends search and summary to Haiku or Sonnet, repeated drafting to Sonnet, and big piles of sources to Opus
- **Track:** status: partly | by: claude.dev (Addy Osmani) | from: anthropic | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: model-choice, subagents, effort, sonnet-5.5, haiku-5.5, opus-5.5 | see: M7
- **What it says:**
  - **Helpers that search, read logs or summarize:** Haiku 5.5 or Sonnet 5.5. "Wrong answers are cheap to spot, and the main model has the judgment calls anyway".
  - **Repeated agent tasks such as investigation, review or drafting:** Sonnet 5.5 at medium.
  - **A document built from a large pile of source material:** start on Opus 5.5.
  - **Everyday documents, slides and spreadsheets:** Sonnet 5.5 at high.
- **Source:** Which Claude model should you build with?, https://claude.dev/blog/which-claude-model-should-you-build-with. Read in full.
- **Kind:** documented. The blog speaks as Anthropic but doesn't name its publisher.
- **Current?** Partly. The page still uses 5.5 names. The routing likely carries over to Sonnet 5.6 and Opus 5.6, but the effort levels may not.
- **Find on page:** "Wrong answers are cheap to spot"

#### M4. [Replaced 21 Dec 2026, see M7] Anthropic's Fable 5.2 launch called Opus 5.5 its strongest daily driver
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: 2026-11-09 | checked: 2026-12-28 | shelf: never | about: model-choice, claude-lineup, opus-5.5, fable-5.2, sonnet-5.5, haiku-5.5 | see: M7
- **What it says:** For most coding and knowledge tasks, start with Opus 5.5, "our strongest daily driver", then move by the scope and complexity of the work: up to Fable or Mythos, or down to Sonnet 5.5 or Haiku 5.5. "Fable and Mythos are best for the most ambitious, open-ended technical work."
- **Source:** Fable 5.2 launch post, https://www.anthropic.com/claude-fable-and-mythos-5-2. Read in full.
- **Kind:** documented. The maker's advice.
- **Current?** No for the starting model, now Opus 5.6 (M7). Nothing newer contradicts the line on Fable.
- **Find on page:** "our strongest daily driver"

#### M5. [Replaced 21 Dec 2026, see M8] In November, Fable 5.2 led Artificial Analysis's general index, 65 to Opus 5.5's 59
- **Track:** status: replaced | by: Artificial Analysis (reported by OfficeChai) | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: never | about: benchmarks, leaderboards, pricing, effort, fable-5.2, opus-5.5 | see: M8
- **What it says:** Intelligence Index v5.0.1: Fable 5.2 (max) 65, Opus 5.5 (max) 59. Fable 5.2 at high scored 62 with about 40% fewer output tokens than Opus 5.5 at max. At max, Fable cost about 2.6 times as much per task ($26.5 against $10.0). The gains were in scientific reasoning, knowledge and coding. The index doesn't test prose.
- **Source:** Fable 5.2 tops the Artificial Analysis Intelligence Index, https://officechai.com/ai/anthropic-jumps-to-top-of-artificial-analysis-intelligence-index-with-fable-5-2-beats-gemini-4-carbon-by-5-points. Read in full. (November cited The Decoder for the cost.)
- **Kind:** measured, second-hand.
- **Current?** No. The index has a new version, and Opus 5.6 leads it (M8).
- **Find on page:** "within the confidence interval of Opus 5.5"

#### M6. Anthropic's page for Fable 5.2 mentions long agent runs, research and finished documents, not creative or personal writing
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: model-choice, claude-lineup, pricing, fable-5.2, opus-5.6, sonnet-5.6
- **What it says:** "Typical uses include agent sessions that run for hours, multistep deep research," and analysis carried through to a finished document, spreadsheet or deck. Prices per million tokens in and out: Fable 5.2 $8 and $40, Opus 5.6 $4 and $20, Sonnet 5.6 $2 and $10 (the 5.5 models cost the same). In November the Models overview described Opus 5.5 as for "long-running agentic coding and knowledge work" and Sonnet 5.5 as "The best combination of speed and intelligence".
- **Source:** Fable 5.2 overview, https://platform.claude.com/docs/en/models/fable-5-2/overview. Read in full.
- **Kind:** documented.
- **Current?** Yes. Its comparison table now lists the 5.6 models.
- **Find on page:** "Typical uses include agent sessions that run for hours"

#### M7. Anthropic now says to start with Opus 5.6 and use Fable 5.2 for the hardest reasoning and longest agent work
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: model-choice, claude-lineup, effort, prompting, writing, opus-5.6, fable-5.2, sonnet-5.6, haiku-5.5
- **What it says:** "start with Claude Opus 5.6 for most workloads"; use Fable 5.2 for demanding reasoning and long agent work, or when your own tests on Opus 5.6 at higher effort still fall short. Default effort is medium on Opus 5.6, Sonnet 5.6 and Haiku 5.5, and high on Fable 5.2. Anthropic's developer blog still picks Fable 5.2 for leading other agents and for days of unattended work. It adds that an old writing rule like "sacrifice grammar" in your `CLAUDE.md` can make Opus 5.6's replies hard to read; take that rule out and keep the rest (more in `Current models.md`, J1).
- **Source:** Models overview, https://platform.claude.com/docs/en/models/overview (live); Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6 (21 December 2026). Both read in full.
- **Kind:** documented. The maker's advice, not a test.
- **Current?** Yes: the live page said this on 28 December, after the 5.6 release.
- **Find on page:** "start with Claude Opus 5.6 for most workloads" and "leading other agents and for days of unattended work"

#### M8. Opus 5.6 now leads Artificial Analysis's general index, 65 to Fable 5.2's 62
- **Track:** status: current | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: benchmarks, leaderboards, pricing, opus-5.6, fable-5.2, sonnet-5.6, opus-5.5, gpt-6.3-astra
- **What it says:** Index v5.1 (the page now says v5.1.1): Opus 5.6 (max) 65, Fable 5.2 (max) 62, GPT-6.3 Astra 61, Sonnet 5.6 (max) and Gemini 4 Neon (xhigh) 59, Opus 5.5 (max) 55. Opus 5.6 at xhigh matches Fable 5.2 at max for about a tenth of the cost per task ($3.35 against $32.63). The index doesn't test prose, so this says nothing direct about writing.
- **Source:** https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index; costs and the scores below Fable 5.2 from The Decoder, https://the-decoder.com/anthropic-launches-claude-opus-5-6-and-sonnet-5-6-with-improved-computer-use-and-spatial-reasoning (21 December 2026). Main results read.
- **Kind:** measured. Independent.
- **Current?** Yes. The scale differs from v5.0.1, so don't compare with M5.
- **Find on page:** "$3.35 versus $32.63"

## Not covered

- **Not found:** any blind test by people of Opus 5.6 against 5.5 or Fable 5.2 at high effort or above; any test of these models at finding faults in prose; any test on personal writing.
- **Not read:** the subscriber part of Every's reviews of Fable 5.2 and Opus 5.6, and EQ-Bench's own table.
- **In other files:** the rest of the 5.6 lineup and its habits (`Current models.md`, section J), and building and calibrating judges (`Judging subjective work.md`).
