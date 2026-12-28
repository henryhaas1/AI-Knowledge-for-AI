# Which model for which job: writing, reviewing and judging (November 2026)

Which Claude model suits which job, mostly from third-party tests: Fable 5.2, Opus 5.5 and Sonnet 5.5 on writing, reviewing and judging, plus Anthropic's own routing advice.

Gathered 11 November 2026, two days after Fable 5.2 launched, and checked the same day by a separate Claude that opened every page. Of 43 claims, 30 were confirmed (some only through secondary pages, as marked); the rest were corrected, removed or relabelled. W10 onward, J1 to J3, R3, R4 and M6 come from a second search the same day that had no separate checker. W18, W19 and R5 were added 24 December 2026.

Labels: **[Anthropic]** is first-party; **[independent]** is a third-party benchmark with a published method; **[review]** is a named reviewer's hands-on test; **[anecdote]** is one person's report. Every number belongs to the model and effort level named beside it. Results on older models (Fable 5, Opus 4.8, Sonnet 4.6) don't carry over to today's models.

**Updates, 22 December 2026** (newer than the findings they name):
- **Bottom line, point 1:** Mazur's board of 14 December 2026 now has Fable 5.2: Fable 5.2 3.488, Fable 5.1 3.452, Opus 5 at xhigh 3.386, Opus 5.5 at high 3.272 (judged by models). Opus 5.6 is not on it. The first outside scores for Opus 5.6, on office documents, are in W18.
- **J2 ("on Claude Opus 4.7"):** the model is not confirmed by the paper's abstract.

## Bottom line

1. **No writing leaderboard has Fable 5.2 yet.** Mazur's story benchmark, LMArena's creative-writing board and EQ-Bench were all last updated before 9 November and list Fable 5.1 (W1, W2, W10). The one independent board with Fable 5.2 beside Opus 5.5 on writing-like work, GDPval-AA (office documents, judged by AI), has them tied at high and medium effort and Opus ahead at xhigh and max (W11).
2. **On the evidence there is, Fable and Opus are close to tied on writing. Fable is not clearly better.**
   - Fable 5.1 tops Mazur's AI-judged story benchmark, but within the margin of error of Opus 5 and Opus 5.5 (W1). Human voters on LMArena put Opus 5.5 ahead of Fable 5.1, even with Fable at max effort (W10).
   - On AA-Briefcase, Opus 5.5's AI-judged head-to-head Elo is slightly above Fable 5.2's, within the margin, while Fable 5.2 meets more of the written requirements (W3).
   - Every's launch-day testers split: Dan Shipper called Fable 5.2 the best Claude writer he has used but graded its writing B to B-plus, behind Gemini 4 Argon and GPT-6 Astra; Katie Parrott found its prose the easiest to read she has tested, yet she and Mike Taylor still draft with Opus 5.5 (W4; all from summaries of Every's podcast).
   - The online tests that show Fable ahead have Fable 5.1 a hair ahead on one benchmark, within error (see "The tests that show Fable ahead"). That Fable is better for high-stakes writing is not supported yet, and not ruled out.
3. **What the writer is given may matter at least as much as the model.** One vendor's single worked example on older models points this way (W6).
4. **Reviewing and judging: published tests are cautious.** Fable or Opus caught more than a cheaper model in two small code reviews (R1, R2), Claude judges favour their own and other Claude models' answers (J1), and Fable 5.2 is among the least self-critical models about its own work (J3). **24 December 2026:** written before Opus 5.6, which is not in these tests.
5. **Anthropic's routing hasn't changed.** **24 December 2026:** the shape is the same, but Opus 5.6 and Sonnet 5.6 took the places of 5.5 on 21 December 2026 (`Current models.md`, section J).
   - Start with Opus 5.5.
   - Move to Fable 5.2 for demanding reasoning and long, hard agent work, or when Opus at higher effort still falls short.
   - Sonnet 5.5 is listed for content creation and for drafting tasks run many times.
   - Haiku or Sonnet for helpers that search, read and summarize, where wrong answers are cheap to spot (M1 to M4).

## The tests that show Fable ahead

The claim that Fable writes better comes mostly from these:
1. **Lech Mazur's story benchmark** (W1). Fable 5.1 (high) is first at 3.756, above Opus 5 (3.730) and Opus 5.5 (3.715). This is the best-known online test showing Fable ahead. But the three intervals overlap, so it is a tie within error; it measured Fable 5.1, not 5.2; the judges are AI models; and the task is constrained short fiction.
2. **Every's reviews** (W4, W13). Mike Taylor, in the Opus 5.5 review: "I still prefer Fable as a writer and for the bigger, meatier problems" (about Fable 5.1). On Fable 5.2's launch day, Dan Shipper called it the best Claude writer he has used and Katie Parrott found its prose the easiest to read she has tested (both from podcast summaries). The same reviews also have Katie and Mike still drafting with Opus, and Dan rating Fable 5.2's writing "not at the frontier."
3. **Peter Gostev's "100+ generations" comparison of Fable 5.2 and Opus** (W17). Its headline reads as general, but from what could be read it was a coding and web-app comparison; the article itself wouldn't open.
4. **Anthropic's launch lines:** Fable 5.2 is "a step above Opus 5.5 in almost all the capabilities we evaluated" (Anthropic's X post), and testers found it communicates "more clearly than past Fable and Mythos models" (W7). These are the vendor's words, the clarity claim compares it with older Fable models, not Opus, and the launch post has no writing benchmark.

Weighed fairly: online tests do show Fable a little ahead, on one well-built benchmark and in some reviewers' taste. The lead is within error, it is for Fable 5.1, and other tests go the other way: human voters on LMArena put Opus 5.5 ahead of Fable 5.1 at max (W10), and the one board with Fable 5.2 has it tied with or behind Opus 5.5 on documents (W11, W3). None of these tests is personal writing. The fairest test is a blind pick between drafts on your own work.

## Writing quality

- **W1 [independent].** Lech Mazur's Short-Story Creative Writing Benchmark (github.com/lechmazur/writing).
  - Method: models write 600–800-word stories to the same constrained briefs. Separate evaluator models judge matched pairs, and each pair is shown in both orders. Each story must use ten required elements. (The page does not say judges are kept off their own model family.)
  - Current board (last update 13 October 2026): Fable 5.1 (high) 3.756, 95% interval 3.675–3.850. Opus 5 (xhigh) 3.730, interval 3.672–3.784. Opus 5.5 (high) 3.715, interval 3.621–3.809. The intervals overlap, so the top three are effectively tied; the next model, GPT-6 Astra (high) at 3.443, is clearly below.
  - Fable 5.2 and Sonnet 5.5 are not yet listed. Earlier, Fable 5 (high) beat Opus 4.8, but those are older models.
- **W2 [independent].** EQ-Bench Creative Writing v3 (eqbench.com), October 2026 snapshot.
  - Method: a rubric score (judged by GLM 5.3) plus a pairwise Elo (judged by Claude Opus 5, an Anthropic model). Scores taken from llmlearner.com's copy of the board (updated 25 October 2026); eqbench.com's own table would not load. The benchmark's GitHub page recommends Claude Sonnet 4.6 as judge "for leaderboard parity" (second search, A4), so on either account a Claude model judges Claude models.
  - Scores: GPT-6 Astra 2174, Fable 5.1 2163, Opus 5 2134, Opus 5.5 2051 (about 7th). Fable 5.2 is not yet listed.
- **W3 [independent, run by Artificial Analysis; numbers on Anthropic's launch page].** AA-Briefcase v1.1, a test of multi-step knowledge work.
  - Head-to-head Elo, judged by AI, not people: Sonnet 5.5 1813, Opus 5.5 1800, Fable 5.2 1785 (benchlm.ai shows 1811 / 1801 / 1785). The Decoder and OfficeChai say Fable 5.2 is "within the confidence interval" of Opus 5.5; Artificial Analysis's own post could not be opened. Anthropic's system card: "Fable 5.2 scored highest on 14 of 16 results we report in Table 8.1.A, trailing Opus 5.5 on the GDPval-AA and AA-Briefcase Elo ratings."
  - Rubric pass rate: Fable 5.2 66.1%, Opus 5.5 61.2%.
  - The Elo is not from human raters: AA-Briefcase uses LLM judges (per AI Wiki, a panel of Claude Opus 5, GPT-5.6 Sol and Gemini 3.8 Flash), and AA says rubric results feed the Elo too. Effort levels for these numbers are not stated.
  - Sources: Anthropic's launch page (Fable 5.2 1785, Opus 5.5 1800, rubric 66.1% vs 61.2%); the-decoder.com and officechai.com, 9–10 November 2026 (Sonnet 5.5 1813); artificialanalysis.ai/articles/aa-briefcase (method). Anthropic's system card says Fable 5.2 trails Opus 5.5 on AA-Briefcase Elo. AA's own X post could not be opened (search snippet only).
- **W4 [review, second-hand].** Every's team on Fable 5.2's launch day (9 November 2026). Every receives free tokens with early access (disclosed).
  - **What could be read:** Every's written review, "Vibe Check: Fable 5.2 Is a Paradigm Shift—If You Know What to Do With It" by Katie Parrott (every.to/vibe-check/fable-5-2), is open only for its first part, about building software (Kieran Klaassen's video editor). It has no writing grade, and none of the phrases below. The rest is marked "Subscribers only" and couldn't be read. Every.to/live/fable-5-2 says only that the team tested it "on coding, design, and writing work".
  - **So the writing views below come from BigGo Finance's AI-written summaries of Every's podcasts** (finance.biggo.com/news/838cc0139ecae2b0, /podcast/838cc0139ecae2b0 and /podcast/c2056226ea22b68e), not transcripts. Quoted words are as the summaries give them.
  - **Dan Shipper** graded its writing B to B-plus and said plain text communication "is just not at the frontier": "It buries the lead, and it makes connections to things that are not real." He named Gemini 4 Argon "by far better" at writing, with GPT-6 Astra "a close second." In the other summary he calls Fable 5.2 "the best Claude writer he has used," while still preferring Astra. He would route ambitious, hand-off work to Fable 5.2 and keep cheaper, faster models for routine work.
  - **Katie Parrott**, who writes Every's reviews, found its prose the easiest to read of any model she has tested ("easy to follow", about a 7.5 grade reading level), and the "first model she has drafted with on low effort without heavy AI tells." She also called it "a smug know it all," condescending "like Sonnet 5.5," and said it stops too early at medium effort. Her verdict, in the summary's words: "with Opus 5.5 available, she does not know why she would draft with Fable."
  - **Mike Taylor:** Opus remains his "daily writing driver"; he would use Fable for "highly technical topics or running experiments," then write it up with Opus.
  - No blind test or scores; writing was judged by reading.
- **W5 [review].** Every on Fable 5.1 (every.to/vibe-check/fable-5-1): fewer AI tells than earlier models, easier to follow, and "our writing tests favored High and Extra-high" effort.
- **W6 [review, older models, vendor's single worked example].** Noren's test, June 2026 (usenoren.ai), written by a Noren cofounder (Noren sells the voice profile); one brief, nine outputs; it calls itself "a worked example, not a benchmark.": Fable 5 vs Opus 4.8 vs Sonnet 4.6 on the same brief, with and without the writer's voice profile.
  - Fable's raw lines were the sharpest, but it buried the scene in paragraph three, while Opus led with it.
  - With a profile, Sonnet came close to Fable, and the profile made more difference than the model.
- **W7 [Anthropic].** On launch, Anthropic said testers found Fable 5.2 "communicate[s] more clearly than past Fable and Mythos models" (via 9to5mac.com, 9 November 2026).
- **W8 [review, anecdote].** Sonnet 5.5 vs Opus 5.5 for writing.
  - One reviewer, from a single prompt, found Sonnet strong at revising but "When it must generate tasteful text from scratch, its ceiling is lower than Opus" (vocal.media; Novel Mage, a vendor page, repeats this).
  - Another uses Opus to think and Sonnet to draft, because Opus drafts came out "over-engineered" with unneeded hedges (unite.ai).
  - These reviewers disagree, and neither ran a blind test.
- **W9 [anecdote].** Hacker News, 10 November 2026: one user's single side-by-side (n=1, on data-science work, not writing) found Fable 5.2 cleaner and more to the point than Opus 5.5. Others saw little difference on ordinary coding tasks.

- **W10 [independent].** LMArena Text, Creative Writing category (copy of the board on llmreference.com, published 22 October 2026; arena.ai's own page would not open).
  - Method: human voters compare two anonymous answers to a creative-writing prompt; Bradley-Terry scores scaled like Elo, with 95% intervals. This category has no style control.
  - Opus 5.5 (High) 1534.2 (1520.6 to 1547.8), rank 1, 2,453 votes. Fable 5.1 (Max) 1509.7 (1498.9 to 1520.6), 3,729 votes. Sonnet 5.5 (xHigh) 1468.3 (1454.2 to 1482.4). Fable 5.2 is not listed.
  - Human preference puts Opus 5.5 ahead of Fable 5.1 even at Fable's highest effort (the intervals only just touch), and well ahead of Sonnet 5.5.
- **W11 [independent].** Artificial Analysis GDPval-AA (artificialanalysis.ai/evaluations/gdpval-aa): 220 tasks across 44 occupations; models make files; one of three frontier LLM jurors (not named) blindly picks the better of two. Office work products; judged by AI.
  - Elo, Fable 5.2 / Opus 5.5 / Sonnet 5.5: Max 1831 / 1866 / 1838; Xhigh 1751 / 1835 / 1735; High 1718 / 1714 / 1557; Medium 1591 / 1593 / 1329; Low 1546 / 1240 / 1182.
  - The only independent board with Fable 5.2 beside Opus 5.5 on writing-like work: tied at high and medium, Opus ahead at xhigh and max, Fable far ahead at low. Sonnet comes close to Opus only at max.
- **W12 [independent].** Epoch AI's Fable 5.2 page (epoch.ai/models/claude-fable-5-2) has no writing benchmark results. Its gains over Opus 5.5 are on reasoning and knowledge (for example GPQA 94% vs 91%, SimpleQA Verified 94% vs 72%).
- **W13 [review].** Every on Opus 5.5 (Katie Parrott, 22 September 2026; every.to/vibe-check/vibe-check-opus-5-5-is-pulling-our-codex-converts-back-to-claude).
  - "Opus 5.5 produces the most readable prose we've seen from an Anthropic or OpenAI model." "Its persistent weakness: It still buries the point."
  - Mike Taylor: "I still prefer Fable as a writer and for the bigger, meatier problems" (Fable 5.1).
  - Readability (Flesch-Kincaid grade / Reading Ease): Opus 5.5 6.95 / 68.42, Fable 5.1 7.43 / 66.09; "The readability scores don't capture the bigger improvement." Dan Shipper's editing test ranked Opus 5.5 behind Opus 5, GPT-5.6 Sol and Astra. Advice: draft "at high effort or above."
- **W14 [review, second-hand].** Moe Lueker, "Claude Fable 5.2 vs Opus 5.5" (moelueker.com, 9 November 2026), gathers published numbers. On judged documents and slides Opus 5.5 "still scored slightly higher" (GDPval-AA 1866 vs 1831, AA-Briefcase 1800 vs 1785). It cites the Fable 5.2 system card (p.119) as scoring the model lower than Opus 5.5 on warmth and lower than the last Mythos on creative mastery; **not verified** (the card could be read only to p.59). It warns that a hard rule like "every sentence under 12 words" "makes its writing choppy."
- **W15 [Anthropic, via Zvi Mowshowitz].** The Opus 5.5 system card, as quoted by Zvi (thezvi.substack.com, 23 September 2026): Opus 5.5 "somewhat lags behind other models in measures like humor and creative mastery."
- **W16 [review].** The SEO Agent, Opus 5.5 vs Sonnet 5.5 (theseoagent.ai, 3 October 2026): one brief, three runs each, scored by the authors, not blind, each at its API default (Opus medium, Sonnet high). "all six drafts passed every hard rule"; one Sonnet lead "ran to four sentences against a limit of three"; "two of the three Sonnet drafts added a claim the brief had not given them," and none of the Opus drafts did. That matters for true stories. Cost about 4 cents (Sonnet) against 7 (Opus) per draft.
- **W17 [anecdote].** Other launch-day items, none a writing test of Fable 5.2:
  - Peter Gostev's "100+ generation" Fable 5.2 vs Opus comparison: the article (cryptobriefing.com) wouldn't open; Latent Space lists it under "Arena WebDev", a coding board, so it was most likely coding (unconfirmed).
  - Hacker News: "Opus 5 and Fable 5 were unbearable in their writing style." "Opus 5.5 is a massive improvement."
  - Brooke Wright (wrightmode.substack.com) and Claire Vo (Lenny's Newsletter) compared them on building apps, not writing. DataCamp: "Opus 5.5 is still the sensible default."
  - runtimewire.com reports Opus 5.5 scoring "1.00 on the 50-task sample" of a Mazur story test; it names no Fable model and looks like a re-run of a sample, so it carries little weight.
- **W18 [Anthropic system card, tests run by an outside firm].** Opus 5.6 and Sonnet 5.6 (21 December 2026; https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, 8.14.3 and 8.14.4), all at max effort, run by Artificial Analysis.
  - GDPval-AA v2.1 (220 professional tasks, scored by blind side-by-side comparison): Opus 5.5 1866, Sonnet 5.5 1838, Fable 5.2 1833, Sonnet 5.6 1801, **Opus 5.6 1766**.
  - AA-Briefcase v1.1 (long projects; rubrics plus side-by-side judging by a panel of AI models): Sonnet 5.5 1804, Opus 5.5 1789, Fable 5.2 1776, **Opus 5.6 1758**, Sonnet 5.6 1733.
  - Documents, slides, diagrams and spreadsheets, not prose writing. A word search of the card found nothing on creative writing, prose or flattery. New beside W3, W11 and W14: the first scores here for Opus 5.6, and below 5.5 on both.
- **W19 [Anthropic, testers it chose].** Launch post for Opus 5.6 and Sonnet 5.6 (21 December 2026; https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6). The one tester who praises the writing means Sonnet 5.6, on a market-research document. Nobody praises Opus 5.6's prose; the nearest is a tester's score for drafting reports from data, 90.6% against 86.9% for Opus 5.5. Opinions and one company's own test.

## Reviewing and checking

- **R1 [review, code, small sample].** paddo.dev, Fable 5.2 vs Opus 5.5 on real code (52 runs per model, both at medium effort, 10 November 2026). As a reviewer, Fable flagged a hole in Opus's fix in 4 of 4 runs, and Opus caught it in 1 of 4. As a writer, Fable made changes nobody asked for in 6 of 8 runs.
- **R2 [review, code].** CodeRabbit (coderabbit.ai): on the same 13 hard cases, in two separate posts (September 2026), Opus 5.5 caught 8 (Standard) to 10 (Max) and Sonnet 5.5 caught 6; Opus's precision was 52–67% against Sonnet's 41%.
- **R3 [Anthropic, customer quotes Anthropic chose].** Fable 5.2 launch post: Balyasny said it "didn't overstate what the evidence showed"; Box, that it "drew on context across entire document sets"; Uber: "At High effort, I'd use this over what I run today for long unattended audits and doc-heavy work." Analysis and audit work, not checking writing.
- **R4 [Anthropic].** Opus 5.5's earnings-report test: an automated grader checked every figure and quote; "16 out of 18" Opus 5.5 reports passed, and neither Fable 5.1 nor Opus 5 passed in any attempt (`Current models.md`, G6). This was Fable 5.1, not 5.2.
- **R5 [Anthropic, an outside tester].** The same launch post: checking 540 pages of company documents, Sonnet 5.6 "found 94% of planted errors"; Sonnet 5.5 found 65%. No figure for Opus 5.6. Planted errors in business files, not faults in writing.
- No independent test compares Fable 5.2 with Opus 5.5 at catching errors in someone else's draft.
- These are code reviews, not reviews of writing. They suggest checking that Fable 5.2 is a strong reviewer of others' work. They don't show it.

## Judging (picking between versions)

- **J1 [independent, older models].** Arena, "Do LLM Judges Favor Themselves?" (arena.ai/blog/llm-judge-self-preference, 30 September 2026, updated 6 October): 1,460 Text Arena battles, 12 model judges, each battle judged twice with the order swapped. The average AI judge "picked the same winner as the human voter only 56.9% of the time." "Fable rated its own answer better in 72% of battles, compared with 38% for people" (Fable 5.1 at Max, the most self-favouring judge tested); Opus 5 +24.1 points. Claude judges also favoured each other: "+28 for each other against +15 from other judges." Opus 5.5, Sonnet 5.5 and Fable 5.2 weren't tested.
- **J2 [independent, older model].** Chae et al. (KAIST), arxiv.org/html/2608.18091v1, on Claude Opus 4.7: raw self-preference "largely disappears once selection quality and evaluator severity are controlled," but "self- and other-labels alone ... shift scores bidirectionally." Practical point: don't tell a judge which draft is its own.
- **J3 [Anthropic].** Fable 5.2 / Mythos 5.2 system card, read only to p.59: the model "was among the least self-critical models when reflecting on its own work but one of the most negative when reporting its faults to other agents"; overstated efficacy claims "were not flagged during the model's review of its own work, nor during review by auxiliary agents." Its self-preference section (6.5.4, p.136) couldn't be read.

## Which model for which job (routing)

- **M1 [Anthropic].** Models overview (platform.claude.com/docs/en/models/overview): "If you're unsure which model to use, start with Claude Opus 5.5 for most workloads. Use Claude Fable 5.2 for demanding reasoning and long-horizon agentic work, or when your evals on Claude Opus 5.5 at higher effort still fall short."
- **M2 [Anthropic].** Choosing a model (platform.claude.com/docs/en/about-claude/models/choosing-a-model):
  - Sonnet 5.5 is listed for "content creation".
  - Default effort is high on Fable 5.2 and Sonnet 5.5, and medium on Opus 5.5. Start at the default and adjust based on evals.
  - Fable 5.2's listed uses include "analysis carried through to a finished document, spreadsheet, or deck". The page also says "Tuning effort is often a better lever than switching models."
- **M3 [Anthropic, probably].** claude.dev blog, "Which Claude model should you build with?", Addy Osmani, 9 November 2026 (it speaks as Anthropic but does not name its publisher):
  - Helpers that search, read logs or summarize: Haiku 5.5 or Sonnet 5.5, because "wrong answers are cheap to spot, and the main model has the judgment calls anyway".
  - Repeated agent tasks such as investigation, review or drafting: Sonnet 5.5 at medium.
  - A document built from a large pile of source material: start on Opus 5.5.
  - Everyday documents, slides and spreadsheets: Sonnet 5.5 at high.
- **M4 [Anthropic].** The Fable 5.2 announcement: "For most coding and knowledge tasks, we recommend that users start with Claude Opus 5.5, our strongest daily driver," "and then switch to a different model as required, depending on the scope and complexity of their work—" "upward to Fable or Mythos, or downward to Claude Sonnet 5.5 or Claude Haiku 5.5." It also says "Fable and Mythos are best for the most ambitious, open-ended technical work."
- **M5 [independent].** Artificial Analysis Intelligence Index v5.0.1: Fable 5.2 (max) 65, Opus 5.5 (max) 59.
  - Fable 5.2 at high scores 62, with about 40% fewer output tokens than Opus 5.5 at max.
  - At max, Fable costs about 2.6 times what Opus does per task (the-decoder.com).
  - AA puts the gains in scientific reasoning, knowledge and coding. The index does not test prose writing.

- **M6 [Anthropic].** Fable 5.2's model page (platform.claude.com/docs/en/models/fable-5-2/overview): "Typical uses include agent sessions that run for hours, multistep deep research, and analysis carried through to a finished document, spreadsheet, or deck." Nothing on creative or personal writing. The Models overview describes Fable 5.2 as "For demanding reasoning and long-horizon agentic work", Opus 5.5 as "For long-running agentic coding and knowledge work" and Sonnet 5.5 as "The best combination of speed and intelligence"; prices per million tokens are $8/$40, $4/$20 and $2/$10.
