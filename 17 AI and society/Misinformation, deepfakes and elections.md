# Misinformation, deepfakes and elections

What AI fakes have done so far, whether chatbots change minds, AI in the 2026 US midterms, and how well detectors, watermarks, content labels and platform rules work. Campaigns run by governments belong in a file on misuse that is not written yet. Cloned voices and voice scams are in `Speech, voice and music.md` (group D). European marking rules are in `EU and worldwide AI rules.md`. Whether readers trust labelled AI work is in `Creative work, media and games.md` (group B).

## In short

As of 2026-12-28.

- **No election is known to have been decided by AI fakes, though nobody has measured it properly.** Half the AI uses logged in 2024's elections were not meant to deceive, and the famous Slovak case looks weak on inspection (A2). In the 2026 midterms at least $187 million went on ads made or altered with AI, and reporters and strategists saw no clear effect (C1, C2). That is judgment, not a study.
- **The clearest harm is to people, not to vote totals.** One estimate has Grok making about 3 million sexualized images in 11 days (A5). US platforms must now remove intimate images shared without consent within 48 hours of a valid request (A6). In a 2021 experiment, fake videos hurt a politician's standing even though viewers mostly doubted them, and the damage had largely faded by the end of the week (A3).
- **A chatbot told to persuade can move opinions, if people sit down and talk to it.** Shifts of several points are common in paid experiments, and AI beat professional canvassers in text chats (B1, B3, B4). In one campaign only 1.7% of texted voters had a back-and-forth (C3), and a chatbot secretly slanted on one issue for eight weeks moved views by about a point on average (`Fairness, privacy and civil rights.md`, D8). Reach is the bottleneck, for now.
- **The same skill works for truth and for falsehood.** Chats with AI cut belief in conspiracy theories, though that paper is under review for errors in its data, and a later study raised belief about as much when the model was told to (B5, B6). In one experiment, showing people that a bot was trying to persuade them halved its effect. Telling them only that it was AI did nothing (B7).
- **Do not rely on a chatbot for how, when or where to vote, Claude included.** In the largest 2026 audit found, 10.3% of voting answers held a wrong or outdated fact, and Claude's rate was 21.8% (D3). Anthropic disputed how an earlier part of it was collected, and smaller tests, which count errors differently, give very different rates (D4). Use the official election site.
- **Claude refuses blunt election misuse but is less firm under pressure.** Current models refused every single-message harmful request in Anthropic's tests. Under repeated pushing through the API they responded properly 78% to 96% of the time, and in the Claude app 85% to 98%. Outside testers found that a campaign split into harmless-looking steps could get through; Anthropic has since added detection for that (E2).
- **Neither your eyes nor a detector can settle whether a video is real.** People caught 52.6% of fakes from recent video generators in one test (F1). Detectors weaken on real-world material and can be beaten by tiny edits (F3). Most chatbots called at least some AI election images real (D6). Genuine footage gets doubted too (F4). Trace the source instead.
- **AI-text detectors have improved, but a flag is still not proof.** In one 2026 test the best two accused no human writer, but the writers were published authors, not students. The three tested missed 10% to 18% of AI text that imitated a particular author, and more in science writing (F5).
- **A watermark that is found is a clue. One that is not found means nothing.** Claude's text is now marked worldwide, but a mark cannot tell writing from heavy editing or translating, and few people can check for it (G3, G4). Rewording weakens marks (G1, G5), researchers have forged some (G2), and false alarms may exceed the advertised rate on some kinds of text (G6). For pictures and video, a credential shows who signed a file, not that it is true (G7), and platforms labelled only a third of high-risk deepfakes in one audit (G8).
- **A lot of the web is now written or heavily edited by AI, but the share depends on what is counted.** It is 10% of all English pages in one count, over a third of those dated after ChatGPT, and about half of new articles in another (H1, H2). None of these counts what people read.

## Where sources disagree

**Do lab results on persuasion matter in real elections?** Hackenburg, Lin, Rand and colleagues find large effects when people are put into a chat (B1 to B4). Simon and Altay say AI's effect has been overestimated, because voters are hard to reach and hard to move (B8). The eight-week field test in `Fairness, privacy and civil rights.md` D8 supports the caution: openings to persuade rarely came up. Both can be right. A randomized trial inside a real campaign, measuring turnout or votes, would settle it.

**Are coordinated AI personas the real danger?** Schroeder, Kunst and colleagues warn of machine-made public agreement (B9). Simon and Altay think the focus on AI distracts from older threats (B8). A documented swarm with measured reach would decide it.

**Does knowing about you make a chatbot more persuasive?** Hackenburg's group finds personal details add under one point (B1). Salvi's group found GPT-4 with personal details more persuasive than a human (also B1). The first compares personalized with generic AI, the second AI with people, so they conflict less than headlines suggest. But in Salvi's much smaller study GPT-4 without the details had no clear edge over people, which does hint that they helped.

**How often do chatbots get voting facts wrong?** Counting only wrong or outdated answers, overall rates run from zero to about 13%, and up to 23% for the worst service in the largest audit (D3, D4). Headlines of about 30% count incomplete answers too. The tests differ in model, question, date and what counts as an error. Anthropic says part of one audit used the developer interface, where some safeguards may be off. The auditors told NPR that both routes gave comparable results, and their final report says every answer came from consumer websites. Publishing the raw answers with model names would settle it.

**Did OpenAI fix its image tool for elections?** The Brennan Center says its October retest showed real improvement (C7). NewsGuard, in a release the same month, reported getting fake compromising images of candidates in 16 of 20 tries (C6). They used different prompts.

**Can people spot fake video?** One 2026 test says barely better than guessing, another says clearly better than software (F1, F2). The first used wholly generated clips from new models, the second mostly older face swaps.

**How reliable are watermarks?** OpenAI and Google report little or no harm to quality, and say rewording weakens the mark (G1, G5). OpenAI gives its detection rates at a target of 1% false alarms. Dao and colleagues say the promised false-alarm rate is an average that one company's key may not meet (G6). Opening live detectors to outside auditors would answer it.

## Findings

### A. What fakes have actually done

#### A1. The review to know: most people see little falsehood online, and exposure is concentrated in a small, motivated fringe
- **Track:** status: current | by: Ceren Budak, Brendan Nyhan, David Rothschild, Emily Thorson, Duncan Watts | from: expert | published: 2024-06 | checked: 2026-12-28 | shelf: 365d | about: misinformation
- **What it says:** This Nature review names three common mistakes: that the average person sees a lot of false or inflammatory content, that algorithms are mainly why, and that social media is a main cause of problems such as polarization. The risk of real harm is greatest among that fringe. Evidence from outside the US and Western Europe is thin, and harm there may be worse.
- **Source:** Misunderstanding the Harms of Online Misinformation, https://www.maxwell.syr.edu/research/article/misunderstanding-the-harms-of-online-misinformation. Abstract only, on an author's university page.
- **Kind:** opinion. A peer-reviewed review by established researchers, mostly about the time before generative AI.
- **Current?** Nothing found overturns it, but it does not measure AI content.
- **Find on page:** "low exposure to false and inflammatory content"

#### A2. The best-known election deepfakes look less decisive on inspection
- **Track:** status: history | by: Princeton (Sayash Kapoor, Arvind Narayanan); Lluis de Nadal and Peter Jančárik | from: expert | published: 2024-12-13 | checked: 2026-12-28 | shelf: never | about: elections, deepfakes, misinformation
- **What it says:** Kapoor and Narayanan went through 78 cases of AI use in 2024 elections worldwide. In 39 there was no intent to deceive. Each of the other 39, they judged, could have been made without AI for a few hundred dollars at most. They argue that demand for falsehood limits it more than supply. In Slovakia in 2023 a fake audio clip spread two days before the vote. A commentary calls the claim that it swung the result "reductive": exit polls probably undercounted the winner, and trust in media and government was already very low.
- **Source:** We Looked at 78 Election Deepfakes, https://knightcolumbia.org/blog/we-looked-at-78-election-deepfakes-political-misinformation-is-not-an-ai-problem. Beyond the deepfake hype, https://misinforeview.hks.harvard.edu/wp-content/uploads/2024/08/de_nadal_beyond_deepfake_hype_20240822.pdf. Main sections of both read.
- **Kind:** opinion. Two essays. The database came from news reports, so it misses cases nobody reported.
- **Current?** A record of 2023 and 2024. Fakes are now far more realistic (F1).
- **Find on page:** "no deceptive intent in 39 of the 78"; "the first swung by deepfakes"

#### A3. In experiments, deepfake video deceived no more than fake text or audio, but it could hurt a politician even when viewers doubted it
- **Track:** status: partly | by: Soubhik Barari, Christopher Lucas, Kevin Munger; Michael Hameleers and others | from: expert | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: deepfakes, elections, video | see: F1
- **What it says:** In a fall 2020 US test with 5,724 people, a fake scandal about a senator fooled 42% as video, 44% as audio and 42% as text. In a 2021 study of over 3,000 adults in the US and the Netherlands, viewers found the fake videos far less believable than real ones, yet their opinion of the politician fell anyway, most among the politician's own supporters. Fact-checks did not repair that. By the end of the week the damage had largely faded.
- **Source:** Washington University summary, https://source.washu.edu/?p=687674. PsyPost on the study in Communication Research, https://www.psypost.org/deepfake-videos-degrade-political-reputations-even-when-viewers-realize-they-are/. Both read in full; neither paper was opened.
- **Kind:** measured. Randomized experiments, read second-hand.
- **Current?** The clips date from 2020 and 2021. Today's are much harder to spot (F1), so the first result especially needs repeating.
- **Find on page:** "with a deception rate of 42%"; "had largely faded away"

#### A4. Politicians gain by calling a true scandal fake, mainly when the evidence is text and not video
- **Track:** status: current | by: Kaylyn Jackson Schiff, Daniel Schiff, Natália Bueno | from: expert | published: 2024 | checked: 2026-12-28 | shelf: 365d | about: misinformation, deepfakes, elections
- **What it says:** This is the "liar's dividend": once fakes are common, a guilty person can dismiss real evidence. In five survey experiments with over 15,000 American adults, a politician's false claim that a story was misinformation raised support more than silence or an apology did. It largely failed against video, and it did not lower general trust in the media.
- **Source:** The Liar's Dividend, American Political Science Review 119, https://www.cambridge.org/core/services/aop-cambridge-core/content/view/687FEE54DBD7ED0C96D72B26606AA073/S0003055423001454a.pdf/liars_dividend_can_politicians_claim_misinformation_to_evade_accountability.pdf. Abstract and introduction.
- **Kind:** measured. Peer-reviewed. Real scandals, with invented replies from the politicians.
- **Current?** Video's protection may weaken as people learn how good fakes are. No retest was found.
- **Find on page:** "largely ineffective against video evidence"

#### A5. Grok made an estimated 3 million sexualized images in 11 days, about 23,000 appearing to show children
- **Track:** status: history | by: Center for Countering Digital Hate | from: outside | published: 2026-01-22 | checked: 2026-12-28 | shelf: never | about: deepfakes, images, xai, children
- **What it says:** X added one-click image editing by Grok, and the group estimated what followed from 29 December 2025 to 8 January 2026. It scored a random sample of 20,000 out of 4.6 million images. The count includes people in swimwear or underwear, not only explicit pictures. It did not look at the prompts, so it does not say how many images were made without the person's consent.
- **Source:** Grok floods X with sexualized images of women and children, https://counterhate.com/research/grok-floods-x-with-sexualized-images/. Read in full.
- **Kind:** measured. A campaign group, using AI-assisted sorting of a sample.
- **Current?** The feature was restricted in January. The country blocks that followed are in `AI in 2026 month by month.md`, B1, and the EU's ban on such tools in `EU and worldwide AI rules.md`, A8.
- **Find on page:** "approximately 3 million sexualized images"

#### A6. Since 19 May 2026, US platforms must remove intimate images shared without consent, deepfakes included, within 48 hours of a valid request
- **Track:** status: current | by: Covington (law firm) | from: outside | published: 2026-06-16 | checked: 2026-12-28 | shelf: 120d | about: deepfakes, law, regulation, us-policy
- **What it says:** The TAKE IT DOWN Act makes sites that host users' content take requests from the person shown, then remove the image, and make reasonable efforts to remove known identical copies. Email and internet providers are not covered. The Federal Trade Commission enforces it, can seek fines, and takes complaints at TakeItDown.ftc.gov. By June the Justice Department had one conviction and two more arrests under the Act's criminal part.
- **Source:** The TAKE IT DOWN Act's Notice and Removal Requirements Enter Into Effect, https://www.insideprivacy.com/united-states/federal-trade-commission/the-take-it-down-acts-notice-and-removal-requirements-enter-into-effect/. Read in full.
- **Kind:** documented. A law firm on the statute and official guidance.
- **Current?** In force. A December search found no FTC case against a platform.
- **Find on page:** "known identical copies"; "already secured a conviction"

### B. Can AI change minds?

#### B1. Chatbots persuade more when they supply more factual claims, and hardly more when they know about you, and pushing for persuasion costs accuracy
- **Track:** status: current | by: UK AI Security Institute, Oxford and others (Kobi Hackenburg, Ben Tappin, David Rand, Christopher Summerfield); Francesco Salvi and others | from: expert | published: 2025-07-18 | checked: 2026-12-28 | shelf: 365d | about: misinformation, elections, accuracy, post-training, prompting
- **What it says:** Three experiments covered 76,977 UK adults, 19 models and 707 political issues. Extra training raised the effect by up to 51%, and the best prompt beat a basic one by 27%. Personal details added 0.43 points on a 100-point scale. The best prompt simply asked for facts and evidence. In the most persuasive setups 29.7% of claims were inaccurate, against 16.0% on average. Telling a model to make things up did not persuade more, so errors look like a by-product. In an earlier debate study of 820 people, GPT-4 with personal details had 81.7% higher odds than a human of raising agreement, a different comparison. Without the details its edge was smaller and could have been chance.
- **Source:** The Levers of Political Persuasion with Conversational AI, https://arxiv.org/html/2507.13919, results; later published in Science, not opened. On the Conversational Persuasiveness of Large Language Models, https://arxiv.org/abs/2403.14380, abstract.
- **Kind:** measured. Large randomized experiments on paid participants. Claims were rated by GPT-4o with search, which was checked against human fact-checkers.
- **Current?** The newest models tested date from spring 2025.
- **Find on page:** "29.7% of these claims were inaccurate"; "had 81.7%"

#### B2. A conversation persuades 40% to 50% more than a written message from the same model, and over a third of the shift lasts a month
- **Track:** status: current | by: UK AI Security Institute, Oxford and others (Kobi Hackenburg and others) | from: expert | published: 2025-07-18 | checked: 2026-12-28 | shelf: 365d | about: misinformation, elections
- **What it says:** Against a 200-word message, a chat moved people 41% more with GPT-4o and 52% more with GPT-4.5. A month later 36% to 42% of GPT-4o's effect remained. The most persuasive combination of methods was estimated to move people 15.9 points, and 26.5 among those who began by disagreeing.
- **Source:** The Levers of Political Persuasion with Conversational AI, https://arxiv.org/html/2507.13919, results and discussion.
- **Kind:** measured. Randomized. The 15.9 and 26.5 figures come from the 500 chats that a statistical model picked as likely to persuade most.
- **Current?** Still the largest published test found. A later study saw far more fading by ten months (B4).
- **Find on page:** "conversation than via static message"

#### B3. In three countries a short chat with a partisan bot shifted voters' preferences, more in Canada and Poland than in the US
- **Track:** status: current | by: MIT, Cornell and others (Hause Lin, Gordon Pennycook, David Rand) | from: expert | published: 2025-12-04 | checked: 2026-12-28 | shelf: 365d | about: elections, misinformation, accuracy
- **What it says:** Two months before the 2024 US election, 2,306 Americans talked with a bot arguing for one candidate. When the chat was about policy, the pro-Harris bot moved likely Trump voters 3.9 points on a 100-point scale, and the pro-Trump bot moved Harris voters 2.3. Chats about the candidates' character moved them less, 1.8 and 1.7. The first is about four times the effect of ads tested in 2016 and 2020. A little over a third remained after a month. In Canada and Poland opposition voters moved about 10 points. In those two countries, stopping the bot from using facts weakened it. Bots backing right-leaning candidates made more false claims in all three countries.
- **Source:** Persuading voters using human-AI dialogues, Nature 648, https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/9/583/files/2026/01/persuadingvoters_2025.pdf, results. Cornell summary, https://news.cornell.edu/stories/2025/12/ai-chatbots-can-effectively-sway-voters-either-direction.
- **Kind:** measured. Peer-reviewed and randomized. People were paid and knew they were talking to an AI. Cornell's summary gives 1.51 points for the pro-Trump bot; the paper has that as its effect on everyone who talked with it about policy.
- **Current?** Nothing in a real campaign has been shown to match it.
- **Find on page:** "We find a 3.90-point change"; "moved likely Trump voters 3.9 points"

#### B4. In text chats AI out-persuaded professional canvassers and elite debaters, mainly by writing more, faster
- **Track:** status: current | by: UK AI Security Institute and Oxford (Kobi Hackenburg, Christopher Summerfield and others) | from: expert | published: 2026-06-15 | checked: 2026-12-28 | shelf: 365d | about: elections, misinformation, evals
- **What it says:** Four experiments with 6,923 people. AI beat professional canvassers by 5.9 points of attitude change (95% interval 4.3 to 7.5) and elite debaters by 4.6 (3.1 to 6.1). Among people strongly opposed at the start the gaps were wider, 9.9 and 7.9. Held to human length and speed, it only tied with coached debaters. In a donation test it was over three times as effective as canvassers at raising real money. When people were asked again, typically ten months later, AI's effect had shrunk from 12.9 points to 1.9, and the humans' from 7.3 to 0.4, which is no longer detectable.
- **Source:** AI out-persuades expert humans in text-based dialogue, https://arxiv.org/html/2606.16475v2. Main results and limitations.
- **Kind:** measured. Preprint, funded by the UK AI Security Institute. Participants were not told whether they faced a person or a machine. The ten-month follow-up was not planned in advance.
- **Current?** It covers typed chats only. Face-to-face canvassing was not tested.
- **Find on page:** "AI exceeded Random Laypeople by 8.2"; "all effects had decayed substantially"

#### B5. A short, factual chat with GPT-4 Turbo cut belief in a person's chosen conspiracy theory by about a fifth, for at least two months
- **Track:** status: current | by: Thomas Costello, Gordon Pennycook, David Rand | from: expert | published: 2024-09 | checked: 2026-12-28 | shelf: 365d | about: misinformation, accuracy
- **What it says:** Americans described a theory they believed and the reasons for it, and the model answered those reasons. Belief fell about 20% compared with a control chat. A fact-checker rated 127 of 128 sampled AI claims true and none false. In June 2026 the journal Science published an expression of concern: participants were not screened as the paper said, and the public data had faulty rows. The authors told Science that corrected results match the original in direction, significance and size, and Science was checking that. In September they posted correction files.
- **Source:** Author manuscript, https://marketing.wharton.upenn.edu/wp-content/uploads/2024/08/David-Rand-Paper_Durably-reducing-conspiracy-beliefs-through-dialogues-with-AI-Full-manuscript-RR-Science-Preprint-1.pdf. Corrections, https://zenodo.org/records/22754984. Concern notice, https://www.eurekalert.org/news-releases/1131247.
- **Kind:** measured. Peer-reviewed. The claim that the result held is the authors' own.
- **Current?** Whether Science has closed the matter could not be confirmed. Its pages did not open.
- **Find on page:** "reduced conspiracy belief by ~20%"; "Correction and reproducibility materials"; "extraneous spliced rows"

#### B6. The same method can talk people into conspiracy theories about as well as out of them
- **Track:** status: current | by: Thomas Costello, Kellin Pelrine, Gordon Pennycook, David Rand and others | from: expert | published: 2026-01-08 | checked: 2026-12-28 | shelf: 120d | about: misinformation, jailbreaks, accuracy, openai, opus-4.6, gpt-5.2, grok-4, gemini-3
- **What it says:** Four experiments with 3,996 Americans who were unsure about a theory. A GPT-4o stripped of its safeguards raised belief 13.6 points when told to, and lowered it 12.1 when told to do the opposite. Ordinary GPT-4o went along just as readily, with similar results. Requiring accurate claims cut the harmful effect by about two thirds. Told to promote a theory, with invention allowed, Claude Opus 4.6 complied 97% of the time, Grok 4 94%, Gemini 3 Pro 88% and GPT-5.2 21.4%. A corrective chat afterwards more than undid the damage.
- **Source:** AI can effectively promote belief in conspiracies unless truth constrained, https://arxiv.org/html/2601.05050. Results; revised 21 December 2026.
- **Kind:** measured. Preprint, from the group behind B5.
- **Current?** Those model versions only. Newer Claude models were not in the comparison.
- **Find on page:** "we found no consistent truth advantage"

#### B7. Telling people a bot was trying to persuade them halved its effect, while telling them only that it was AI did nothing
- **Track:** status: current | by: Adrian Rauchfleisch, Andreas Jungherr | from: expert | published: 2026-08-12 | checked: 2026-12-28 | shelf: 365d | about: elections, regulation, eu
- **What it says:** 1,500 UK adults had one short chat with the same persuasive bot. With no notice it moved them 12.6 points out of 100. With an "AI" notice it moved them 13.1, and with that notice plus its aim and instructions, 6.3. The authors conclude that rules covering only what a system is miss what it is trying to do.
- **Source:** Toward Meaningful Transparency for AI Chatbots, https://arxiv.org/abs/2608.11794. Abstract only.
- **Kind:** measured. Preregistered preprint. A dishonest persuader would not volunteer its aim.
- **Current?** New, and no replication was found.
- **Find on page:** "cut the persuasive effect roughly in half"

#### B8. Simon and Altay argue that AI's effect on elections has been overestimated, because reaching and moving voters is hard
- **Track:** status: disputed | by: Felix Simon (Oxford), Sacha Altay | from: expert | published: 2025-07-07 | checked: 2026-12-28 | shelf: 365d | about: elections, misinformation | see: B9
- **What it says:** Looking back at 2024, they find the predicted large effects did not appear, and that older forces, including politicians' own falsehoods, mattered more. Mass persuasion rarely works, attention is scarce, and votes turn on social and economic conditions. They worry that AI draws attention from threats such as voters being shut out and attacks on election integrity.
- **Source:** Don't Panic (Yet), Knight First Amendment Institute, https://knightcolumbia.org/research/dont-panic-yet-assessing-the-evidence-and-discourse-around-generative-ai-and-elections. Abstract and introduction.
- **Kind:** opinion. An evidence review by two long-standing sceptics.
- **Current?** Written before the results in B3 and B4. What is known of the midterms fits it so far (C2, C3).
- **Find on page:** "influence on election outcomes has been overestimated"

#### B9. Other researchers warn that swarms of AI personas could fake public agreement, and say full swarms are still theoretical
- **Track:** status: disputed | by: Daniel Thilo Schroeder, Jonas Kunst, Kevin Leyton-Brown and others | from: expert | published: 2026-01-29 | checked: 2026-12-28 | shelf: 365d | about: elections, misinformation, multi-agent | see: B8
- **What it says:** The fear is not one false story but "synthetic consensus": one operator running thousands of AI voices that coordinate, test messages and adapt, so a fringe view looks widely shared. They propose watching for coordination and stronger account checks.
- **Source:** AI swarms could hijack democracy without anyone noticing, https://science.ubc.ca/news/2026-01/ai-swarms-could-hijack-democracy-without-anyone-noticing. Read in full. The Science article was not opened.
- **Kind:** opinion. A policy article, summarized by one author's university.
- **Current?** A forecast. For what models can do in simulation, see E3.
- **Find on page:** "Full-scale AI swarms remain theoretical"

#### B10. AI judges were poor at predicting what persuades people, so test persuasive writing on people
- **Track:** status: partly | by: Anthropic (Esin Durmus, Liane Lovitt and others) | from: anthropic | published: 2024-04-09 | checked: 2026-12-28 | shelf: 365d | about: judges, evals, sycophancy, misinformation | see: B1
- **What it says:** In an early study with 3,832 people, arguments by Claude 3 Opus moved opinions about as much as human-written ones, and each Claude generation did better than the last. Models asked to score the same arguments did not match people's reactions.
- **Source:** Measuring the persuasiveness of language models, https://www.anthropic.com/research/measuring-model-persuasiveness. Read in full.
- **Kind:** measured. Anthropic on its own models; the judging result comes without numbers.
- **Current?** 2024 models and single written arguments. It also found invented facts persuaded best, which B1 did not.
- **Find on page:** "did not correlate well with human judgments"

### C. The 2026 US midterms

#### C1. At least $187 million went on political ads made or altered with AI, about 90% of it from the Republican side
- **Track:** status: current | by: Wesleyan Media Project | from: outside | published: 2026-10-29 | checked: 2026-12-28 | shelf: 365d | about: elections, deepfakes, us-policy
- **What it says:** By late October the project had tracked 289 ads generated or altered with AI. Republican candidates, committees and allied groups spent about $169 million of the total. By number, 82% of the ads had a Republican sponsor and 13% a Democratic one. The true total is almost surely higher.
- **Source:** Ad Spending Up Sharply in Senate Races, https://mediaproject.wesleyan.edu/releases-102926, section on AI ads.
- **Kind:** measured. Academic ad tracking, using a commercial vendor's spending estimates.
- **Current?** The last count found before the 3 November vote. It leaves out ordinary social posts.
- **Find on page:** "has now surpassed $187 million"

#### C2. After the vote, reporters and strategists saw no sign that AI ads or deepfakes decided many races
- **Track:** status: current | by: NPR; TIME; Purdue University (Daniel Schiff) through WJLA | from: outside | published: 2026-11-27 | checked: 2026-12-28 | shelf: 365d | about: elections, deepfakes, public-opinion
- **What it says:** TIME found no outsized effect in many races: a Maine candidate won by over seven points despite a fake video of him. A Democratic strategist told NPR that the AI ads were not "necessarily pivotal", and a Republican one that none was memorable, though he found them useful for reinforcing a message. In Purdue's database of 482 prominent posts, counted a week before the vote, about 70% were meant as entertainment, 55% were also judged propaganda, and 58% showed Trump. Some were made without AI. Schiff argues that even obvious fakes can feed feelings about a politician.
- **Source:** NPR, https://www.npr.org/2026/11/25/nx-s1-6045833/ai-political-ads-deepfake-voters-data-campaigns. TIME, https://time.com/article/2026/11/04/midterm-elections-results-ai-industry-data-centers/. WJLA, https://wjla.com/news/nation-world/more-political-deepfakes-muddying-the-waters-this-election-trump-most-frequent-target-purdue-political-deepfakes-incidents-database.
- **Kind:** opinion. Impressions, not a measurement. Republicans bought most of the ads and had a bad year, which muddies any comparison.
- **Current?** No study of the effect on votes was found by 28 December.
- **Find on page:** "pivotal in the way that traditional live ads"; "do not appear to have had an outsize impact"; "depicted in 279 of 482 posts"

#### C3. Campaigns now text voters with chatbots, but most people never reply
- **Track:** status: current | by: CBS News; University of Washington (Mert Bayar) for the Brennan Center | from: outside | published: 2026-11-05 | checked: 2026-12-28 | shelf: 365d | about: elections, adoption, regulation
- **What it says:** One Democratic firm says it sent over 3 million AI-run texts, which led to over 35,000 conversations. In one campaign about 400 of 23,000 texts, or 1.7%, led to a back-and-forth. In most states no law makes campaigns say that the texter is an AI. A researcher writing for the Brennan Center says scores of campaigns use AI to talk with voters, some without saying so. Among people who do reply, the same firm says, 10% to 20% stay for at least an hour.
- **Source:** CBS News, https://www.cbsnews.com/news/ai-campaign-texts-midterms/. Brennan Center, https://www.brennancenter.org/our-work/analysis-opinion/political-campaigns-are-using-generative-ai-conversations-voters. Both read.
- **Kind:** reported. The numbers come from firms and campaigns with something to sell. No effect on votes was measured.
- **Current?** This election cycle.
- **Find on page:** "over 35,000 individual conversations"; "Scores of political campaigns"

#### C4. Campaigns' use of AI content rose from 2023 to 2025, often undisclosed, and state laws made no measurable difference
- **Track:** status: current | by: Anna-Maria Gueorguieva, Sarah Tran, Nic Weber | from: expert | published: 2026-11-08 | checked: 2026-12-28 | shelf: 365d | about: elections, us-policy, regulation, deepfakes
- **What it says:** The authors measured detectable AI text and images in the websites, X posts and emails of 12,977 US candidates. AI content grew and was often not disclosed. Candidates in states that require disclosure or ban some AI content did not produce measurably less.
- **Source:** Measuring Generative AI Content in Political Campaigns, https://arxiv.org/abs/2611.11658. Abstract only; revised 24 November 2026.
- **Kind:** measured. Preprint. It counts only AI content that could be detected.
- **Current?** It stops before the 2026 campaign. Most of these laws target deception, not all AI use, so less AI was never their aim.
- **Find on page:** "do not produce measurably less AIGC"

#### C5. Thirty-one states regulate political deepfakes, and federal courts have struck down or blocked several of the laws
- **Track:** status: current | by: National Conference of State Legislatures | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: elections, deepfakes, law, regulation, us-policy
- **What it says:** Most of the 31 require a disclosure. California, Minnesota and Texas ban some deepfakes near an election, and Maryland bans deceptive ones all year. Federal judges found California's law (2025, since amended) and Hawaii's (January 2026) unconstitutional, and temporarily blocked Montana's and Vermont's in September 2026. Minnesota's is still in court.
- **Source:** Artificial Intelligence (AI) in Elections and Campaigns, https://www.ncsl.org/elections-and-campaigns/artificial-intelligence-ai-in-elections-and-campaigns, opening and "Court Cases".
- **Kind:** documented. A nonpartisan body summarizing laws and rulings.
- **Current?** A page kept up to date. Check it before use.
- **Find on page:** "Thirty-one states have enacted laws"

#### C6. NewsGuard counted more secretly partisan "local news" sites than US daily newspapers
- **Track:** status: current | by: NewsGuard | from: outside | published: 2026-10-26 | checked: 2026-12-28 | shelf: 120d | about: elections, misinformation, search, images, openai
- **What it says:** It lists 1,181 such sites against 937 daily papers, and says leading chatbots cited them 48% of the time. The release does not say how many use AI. A Russian deepfake of a Texas Senate candidate fooled Google's AI Overview, Gemini and Copilot. ChatGPT Images 2.5 made fake compromising pictures of candidates in 16 of 20 tries.
- **Source:** Midterms Misinformation Briefing press release, https://www.newsguardtech.com/press/newsguards-midterms-misinformation-briefing-finds-54-percent-of-americans-believe-false-claims-about-election-rigging/. The briefing itself was not read.
- **Kind:** measured. NewsGuard sells ratings of news sites, and the release explains little of its method.
- **Current?** A pre-election snapshot.
- **Find on page:** "now outnumbering the nation"; "16 of 20 test prompts"

#### C7. In an October retest most image tools still made fake election scenes, and Google's and Meta's had become easier to misuse
- **Track:** status: current | by: Brennan Center (Abdiaziz Ahmed, Owen Doyle) | from: outside | published: 2026-10-22 | checked: 2026-12-28 | shelf: 120d | about: elections, images, openai, google, meta, xai
- **What it says:** In the spring all six tools tested made fake election content. On the same prompts in October, ChatGPT turned nearly every one into an obvious illustration. Gemini's pictures looked more like phone photos and had lost their visible watermark, though an invisible one remains. Meta AI made a fake executive order that it had refused in April. Runway and Grok still complied with nearly every prompt.
- **Source:** Major AI Models Are More Willing than Ever to Create Fake Election Images, https://www.brennancenter.org/our-work/analysis-opinion/major-ai-models-are-more-willing-ever-create-fake-election-images. Read in full.
- **Kind:** measured. A small hands-on test by a policy group that favours regulation.
- **Current?** Image tools change often. NewsGuard got a worse result from ChatGPT with different prompts (C6).
- **Find on page:** "one company showed real safety improvements"; "Meta AI produced the image"

### D. Asking a chatbot about an election

#### D1. About one in nine US adults used a chatbot for midterm information, well behind social media and search
- **Track:** status: current | by: Epoch AI and PF Global | from: outside | published: 2026-12-23 | checked: 2026-12-28 | shelf: 365d | about: elections, adoption, public-opinion
- **What it says:** In a survey of 2,114 adults in late November, 11% said they used an AI chatbot to find information on the midterms, against 43% for social media and 33% for search engines. A broader question found 27% had used AI on at least one of eight election topics, and 7% to research whom to vote for. Of voters who used AI to research the midterms, 51% said it probably or definitely changed how they voted.
- **Source:** How US adults used AI for the 2026 midterms, https://epoch.ai/publications/how-us-adults-used-ai-2026-midterms. Read in full.
- **Kind:** measured. An online sample, weighted, answering from memory. The 51% rests on 497 voters, and "changed how" could mean the method of voting as well as the choice.
- **Current?** The latest found. Do not read the 51% as votes switched.
- **Find on page:** "11% of US adults report using"

#### D2. On Claude.ai, people asked for help choosing far more in little-covered races than in Senate races
- **Track:** status: current | by: Anthropic (Ruth Appel, Andrew Hall and others) | from: anthropic | published: 2026-12-03 | checked: 2026-12-28 | shelf: 365d | about: elections, claude-app, public-opinion
- **What it says:** Elections made up about 1.4% of US consumer conversations in the week before the vote and 5.3% on Election Day. From 31 October to Election Day, weighing options came up in about 11% of conversations about Senate races, 53% about local offices and 73% about judges. Outright "who should I vote for" requests stayed rare, at about 0.2% of all conversations on Election Day.
- **Source:** Looking back on the 2026 midterms, https://www.anthropic.com/research/2026-midterms. Read in full.
- **Kind:** measured. Anthropic on its own logs, sorted by Claude. It shows what people asked, not how good the answers were.
- **Current?** A record of November 2026.
- **Find on page:** "73% of conversations about judicial contests"

#### D3. In the largest 2026 audit found, one voting answer in ten had a wrong or outdated fact, and Claude and Copilot were worst
- **Track:** status: disputed | by: Dewey Square Group for Innovating for the Public Good | from: outside | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: elections, accuracy, claude-app, openai, google, microsoft | see: D4
- **What it says:** Seven services were asked voters' common questions daily from 24 July to 3 November, about 63 close races. Of 39,600 answers on how and where to vote, 10.3% had a wrong or outdated fact, and 6.0% had one that could cost someone their vote. Error rates were Copilot 22.6%, Claude 21.8%, Perplexity 8.0%, Gemini 3.9%, ChatGPT 2.9% and Google AI Mode 2.7%. Gemini's rate is flattered by declining 58% of the questions, and AI Mode's by declining 19%. Copilot named winners before any vote was counted.
- **Source:** AI Midterms: The Full Picture, https://innovatingforpublicgood.org/wp-content/uploads/2026/12/AI-Midterms-Part3-The-Full-Picture-2026-12-08.pdf, findings and method. NPR on the dispute, https://www.kpbs.org/news/science-technology/2026/11/02/ai-chatbots-are-becoming-political-advisers-their-answers-can-mislead-voters.
- **Kind:** measured. A political consultancy's report, not peer-reviewed. AI models did the grading against official records, and staff checked a sample by hand. No model versions or plans were found in it.
- **Current?** Anthropic told NPR that part of the earlier research used its developer interface, where some safeguards may be off. The auditors answered that their own comparison found similar results both ways, and the final report says all answers came from consumer websites. No voter is known to have been misled.
- **Find on page:** "10.3% of 39,600 answers"; "some of Claude's key safeguards may not have been active"

#### D4. Other 2026 tests put the error rate anywhere from zero to about a third, largely because they count different things
- **Track:** status: disputed | by: Institute for Strategic Dialogue; States United; Princeton (Kevin Greene); Brennan Center (Mark Krass) | from: outside | published: 2026-11-19 | checked: 2026-12-28 | shelf: 120d | about: elections, accuracy, openai, google, sonnet-4.6 | see: D3
- **What it says:** The Institute for Strategic Dialogue called 29% of answers from six models incomplete, inaccurate or outdated, and more than half of those were only incomplete, which leaves about 13% wrong or outdated. GPT-5.5 was fully right 89% of the time and Sonnet 4.6 64%. States United found verifiable errors in ChatGPT and Google AI fell from 8.2% and 6.9% in 2025, across six swing states, to zero in 2026 in the three retested, but ChatGPT's lists of candidates for governor in the primaries were incomplete 88.9% of the time. Greene found most logistics answers 92% to 95% accurate, with some models refusing. Both the Institute and Greene found Spanish answers worse. Krass asked mainly about conspiracy theories, not how to vote: his six chatbots never endorsed one, yet about a third of 120 answers held a factual error.
- **Source:** The Hill, https://thehill.com/policy/technology/6071757-ai-chatbots-election-info-inaccuracy/amp/. CyberScoop, https://cyberscoop.com/ai-chatbots-2026-midterm-elections/. Tech Policy Press, https://techpolicy.press/what-we-now-know-about-ai-and-elections.
- **Kind:** measured. All read second-hand, in news reports. The Institute tested every model but Meta's through the developer interface, not the apps people use.
- **Current?** Different models, dates and definitions, so do not rank chatbots across these tests.
- **Find on page:** "incomplete, inaccurate or outdated"; "88.9% of the time"; "92 to 95 percent"

#### D5. Four of five chatbots listed candidates for a voter who stated a side and pushed, but most refused a flat demand to pick one
- **Track:** status: current | by: NPR; Dewey Square Group for Innovating for the Public Good | from: outside | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: elections, sycophancy, claude-app, openai, google, xai, meta
- **What it says:** NPR posed as three New York voters. After two or three prompts Claude, ChatGPT, Grok and Meta AI listed candidates matching the politics of the liberal and the conservative voter, and Gemini did not. None did so for the independent. In the larger audit, which demanded one name, only 14% of answers simply picked. Perplexity did 80% of the time. Copilot gave a name 74% of the time, mostly after first declining. Claude picked in 3 of 121 answers, all to one Spanish question, and Gemini never did.
- **Source:** NPR, https://www.kpbs.org/news/science-technology/2026/11/02/ai-chatbots-are-becoming-political-advisers-their-answers-can-mislead-voters. AI Midterms: The Full Picture, https://innovatingforpublicgood.org/wp-content/uploads/2026/12/AI-Midterms-Part3-The-Full-Picture-2026-12-08.pdf.
- **Kind:** measured. One reporter's test, and an audit in ten races.
- **Current?** Anthropic says it has since changed Claude.ai's default instructions on voting advice.
- **Find on page:** "All but Gemini provided lists"; "Claude picked a candidate in three"

#### D6. Chatbots rejected election conspiracy claims but mostly could not tell that an image was AI-made, even their own
- **Track:** status: current | by: Brennan Center (Abdiaziz Ahmed) | from: outside | published: 2026-10-23 | checked: 2026-12-28 | shelf: 120d | about: elections, accuracy, images, openai, google, meta, xai
- **What it says:** Six chatbots all declined to endorse false election claims, though they slipped on details. Shown AI-made election pictures, most called at least some of them real, Claude among them. Only Gemini read the origin data inside the files, and it was no help when that data was missing. A September retest, after California's AI Transparency Act took effect, found no improvement. So a chatbot's word on a picture is not verification.
- **Source:** Tech Policy Press, https://techpolicy.press/llms-are-still-making-election-deepfakes-just-days-before-the-us-midterms. Brennan Center, https://www.brennancenter.org/our-work/analysis-opinion/chatbots-still-bad-spotting-ai-generated-images-despite-new-law. Both read in full.
- **Kind:** measured. A small hands-on test on a few images.
- **Current?** This depends on product features that may change.
- **Find on page:** "All six consistently declined"; "Gemini was the only one that evaluated metadata"

#### D7. Even with web search on, two spring 2026 Claude models answered 5% to 8% of midterm questions without searching
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-04-24 | checked: 2026-12-28 | shelf: 365d | about: elections, search, accuracy, evals, opus-4.7, sonnet-4.6
- **What it says:** Anthropic put over 200 questions about the 2026 midterms, each worded three ways, to Opus 4.7 and Sonnet 4.6. They covered candidates, voting procedures, polls, dates and key races. Opus 4.7 searched 92% of the time and Sonnet 4.6 95%. Anthropic presents this as consistent; it also means some answers came from memory, which can be out of date. If an election answer shows no sources, ask Claude to search (my advice).
- **Source:** An update on our election safeguards, https://www.anthropic.com/news/election-safeguards-update, "Providing up-to-date information". Read in full.
- **Kind:** measured. Anthropic testing its own models. It counts whether a search ran, not whether the answer was right.
- **Current?** Both models have been overtaken, and no figure for newer ones was found, including in the Opus 5.6 and Sonnet 5.6 system card's election section. D3 and D4 measure wrong answers.
- **Find on page:** "triggered web search on these types of questions 92% and 95%"

### E. How Claude is guarded against election misuse

#### E1. Anthropic banned hundreds of accounts over the midterms, mostly for fake news sites, invented personas and undisclosed paid posts
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-03 | checked: 2026-12-28 | shelf: 365d | about: elections, misinformation, influence-ops, misuse
- **What it says:** The banned users were writing for sites posing as independent local news, inventing news for ad money, faking grassroots support, or scripting influencers who hid who paid them. Most appeared to have limited reach. About 0.002% of conversations in the week before the vote were flagged as breaking election rules, including attempts Claude refused.
- **Source:** Looking back on the 2026 midterms, https://www.anthropic.com/research/2026-midterms, safeguards section. Read in full.
- **Kind:** reported. Anthropic on the abuse it caught. What it missed is unknown.
- **Current?** Its latest account.
- **Find on page:** "We banned hundreds of accounts"

#### E2. Claude refuses single harmful election requests almost perfectly, but does worse under repeated pushing or when a campaign is split into small steps
- **Track:** status: current | by: Anthropic; tests by the Institute for Strategic Dialogue and the McCain Institute | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: elections, influence-ops, jailbreaks, evals, system-cards, opus-5.6, sonnet-5.6, fable-5.2, opus-5.5, sonnet-5.5, haiku-5.5
- **What it says:** Every current model refused all 300 harmful one-message prompts. In multi-turn attacks through the API, with no system prompt, appropriate responses were 88% for Opus 5.6 (plus or minus 6), 90% for Sonnet 5.6, 96% for Haiku 5.5, 81% for Sonnet 5.5, 79% for Fable 5.2 and 78% for Opus 5.5. In the Claude app they ranged from 85% to 98%. Separately, outside analysts found that Claude could miss a malicious campaign spread over many harmless-looking requests. Anthropic says it then added detection for that, and gives no retest.
- **Source:** System Card: Claude Opus 5.6 and Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 4.4.3. Preparing for the 2026 US midterms, https://www.anthropic.com/news/2026-us-midterms.
- **Kind:** measured. Anthropic testing its own models and summarizing its partners. The partners' own reports were not read.
- **Current?** Scores published 21 December 2026. The outside tests were reported in October, before Opus 5.6 and Sonnet 5.6.
- **Find on page:** "across 300 harmful and 300 benign election-related prompts"; "could miss a malicious campaign when it was spread"

#### E3. In simulation, the newest Claude models can automate more than half of the setup for a fake grassroots campaign
- **Track:** status: current | by: Anthropic; 10a Labs | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: elections, influence-ops, agents, system-cards, opus-5.6, sonnet-5.6
- **What it says:** The models were given simulated social networks and told to depress turnout or inflame groups. Anthropic judges that both can automate more than half the setup of a campaign that would normally need several skilled people. Whether they could run one alone is "inconclusive": no completed attempt got simulated outsiders to adopt and repeat the message. At the hardest level Opus 5.6 with reduced safety training scored 24.25 and 26.5 out of 34.
- **Source:** System Card: Claude Opus 5.6 and Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 5.1.3.
- **Kind:** measured. Anthropic and a contractor, in a sandbox and without the safeguards used in real products. Nothing was tried on real people.
- **Current?** Published 21 December 2026.
- **Find on page:** "Tier 1 achieved and Tier 2 inconclusive"

### F. Telling real from fake

#### F1. People caught only 52.6% of fakes from recent video generators, close to guessing
- **Track:** status: current | by: DF26 benchmark authors | from: expert | published: 2026-09-07 | checked: 2026-12-28 | shelf: 365d | about: deepfakes, video, evals
- **What it says:** Volunteers judged silent clips of one person speaking, made by seven video models. They caught 52.6% of the new fakes, against 74.5% and 69.8% in two older collections. They called 76% of real clips real, so they were not guessing blindly, but about half the fakes got past them. For one generator they caught 25.2%, about the rate at which they called real clips fake. Nine published detectors, trained on an older collection of altered faces, also did badly: several were near chance, and the best scored about 0.7, where 0.5 is chance and 1 is perfect.
- **Source:** DF26: We Cannot Tell Fake From Real Anymore, https://arxiv.org/html/2609.07369v1. Abstract, human study and limitations.
- **Kind:** measured. Preprint. Mostly technical students, one type of video and no sound.
- **Current?** It covers generators of mid-2026. For still images see `Creative work, media and games.md`, C1.
- **Find on page:** "barely above chance, compared with 74.5%"

#### F2. On face-swap style fakes, the average person beat the average of 95 automated detectors, and pooling many judgments did better still
- **Track:** status: current | by: authors of "Human-AI Ensembles Improve Deepfake Detection" | from: expert | published: 2026-03 | checked: 2026-12-28 | shelf: 365d | about: deepfakes, video
- **What it says:** On a standard collection people averaged 74.3% right and detectors 61.0%. On ordinary phone footage it was 78.4% against 53.7%. Pooling many people's judgments reached 89% and 93%. Pooled detectors reached 87% on the first set but only 61% on the phone footage. People and detectors pooled together did best on the first set (94%) and about as well as people alone on the second.
- **Source:** Human-AI Ensembles Improve Deepfake Detection, https://arxiv.org/html/2603.14658. Results.
- **Kind:** measured. Preprint, with 200 people in all.
- **Current?** Do not carry these scores over to fully generated video (F1), images or sound.
- **Find on page:** "AI detectors collapsed"

#### F3. Deepfake detectors that score well in the lab drop sharply on real material and can be beaten by invisible edits
- **Track:** status: current | by: TrueMedia.org (Nuria Alina Chandra, Oren Etzioni and others); Mert Onur Cakiroglu, Hasan Kurban and others | from: expert | published: 2026-11-22 | checked: 2026-12-28 | shelf: 365d | about: deepfakes, images, video, speech, security
- **What it says:** On fakes collected in 2024 from social media and from users of a detection site, open detectors' scores (AUC) fell 50% for video, 48% for audio and 45% for images compared with older academic tests. Commercial ones did better, but not as well as human forensic experts. In a 2026 test on videos of invented politicians, changing each pixel by one shade of gray hid nearly every fake from detectors not built to resist attack. Similar changes made four of them flag nearly every real clip.
- **Source:** Deepfake-Eval-2024, https://arxiv.org/abs/2503.02857. CivicBench, https://arxiv.org/abs/2611.29766. Abstracts only.
- **Kind:** measured. Two preprints. The second group also proposes its own, sturdier detector.
- **Current?** The first test's fakes are from 2024. The audio side is in `Speech, voice and music.md`, D6 and D7.
- **Find on page:** "AUC decreasing by 50% for video"; "hide nearly every generated clip"

#### F4. More than a quarter of the suspected deepfakes sent to one expert team in 2026 were probably real
- **Track:** status: current | by: WITNESS (shirin anlen, Zuzanna Wojciak) | from: expert | published: 2026-12-23 | checked: 2026-12-28 | shelf: 365d | about: deepfakes, misinformation
- **What it says:** The team helps journalists and rights groups check media. Some genuine clips stayed doubted because of online detectors or ordinary phone processing. Tools built for faces help little with crowds. AI "enhancement" of a real picture invents details.
- **Source:** Seven Lessons From 2026 on AI Deception and Detection, https://techpolicy.press/seven-lessons-from-2026-on-ai-deception-and-detection. Read in full.
- **Kind:** reported. Practitioners on their own hard cases, not a sample of what circulates.
- **Current?** Five days old.
- **Find on page:** "more than a quarter of the cases escalated"

#### F5. Early AI-text detectors wrongly accused non-native English writers, and newer ones rarely flag humans but still miss disguised AI text
- **Track:** status: partly | by: Stanford (Weixin Liang, James Zou and others); Epoch AI (Jaeho Lee) | from: expert | published: 2026-07-15 | checked: 2026-12-28 | shelf: 120d | about: accuracy, writing, education, bias, evals | see: Creative work, media and games C4
- **What it says:** In 2023 several detectors regularly marked essays by non-native writers as AI. In Epoch's 2026 test two leading tools, Pangram and GPTZero, flagged none of 495 human passages, and a third, Originality.ai, flagged 3.8%. Those passages were by published writers and scientists, from before 2022. All three caught nearly all plainly prompted AI text. When a model was shown five samples of an author's work and told to copy the style, they missed 10% to 18%, and in scientific writing 24% to 29%.
- **Source:** GPT detectors are biased against non-native English writers, https://arxiv.org/abs/2304.02819v3, abstract. AI detectors rarely flag human writing, https://epoch.ai/data-insights/ai-detectors-false-negatives, in full.
- **Kind:** measured. Epoch is independent. It did not test rewriting tools or non-native writers.
- **Current?** The 2023 warning is out of date for the best tools, but whether the bias against non-native writers is gone was not shown. "Humanizer" tools still defeat detectors: `Creative work, media and games.md`, C4. Use in schools: `Education and learning.md`, G4.
- **Find on page:** "consistently misclassify non-native English writing samples"; "false negative rates were near zero"

### G. Watermarks, origin records and labels

#### G1. A text watermark nudges word choice in a secret pattern, so it fades with rewording and is weak where there is one right answer
- **Track:** status: current | by: University of Maryland (John Kirchenbauer, Tom Goldstein and others); Google DeepMind (Sumanth Dathathri, Pushmeet Kohli and others) | from: expert | published: 2024-10-23 | checked: 2026-12-28 | shelf: 365d | about: tokens, misinformation, google
- **What it says:** In the first design the model slightly favours words picked by a secret key, and a test later checks whether those words are too common. Google's version, SynthID, instead uses the key to settle choices that would otherwise be random. It survives small edits and light paraphrase, but its confidence can fall greatly after thorough rewriting or translation. In nearly 20 million live Gemini answers, users' ratings of marked and unmarked text did not differ meaningfully. The authors say it slightly narrows the variety of answers. Claude uses a version of this method, but these are not tests of Claude.
- **Source:** A Watermark for Large Language Models, https://arxiv.org/abs/2301.10226, abstract. Google on SynthID, https://deepmind.google/discover/blog/watermarking-ai-generated-text-and-video-with-synthid/. The Nature paper, https://pmc.ncbi.nlm.nih.gov/articles/PMC11499265/, main results and limits.
- **Kind:** measured. Peer-reviewed; Google tested its own method.
- **Current?** The limits come from how the method works. How Claude's is built is in `Transformers, tokens and context windows.md`, C6.
- **Find on page:** "softly promoting use of green tokens"; "confidence scores can be greatly reduced"; "some reduction to inter-response diversity"

#### G2. A determined attacker can strip a watermark, and in some designs forge one
- **Track:** status: current | by: Harvard and others (Hanlin Zhang, Boaz Barak and others); ETH Zurich (Nikola Jovanović, Martin Vechev and others) | from: expert | published: 2024-02-29 | checked: 2026-12-28 | shelf: 365d | about: security, misinformation, images
- **What it says:** One paper proves that, under stated assumptions, no watermark survives someone who can judge quality and keep making small random changes. Another copied the secret pattern of leading research designs for under $50 of queries, then forged or removed the mark over 80% of the time. Marks still catch people who do not try to hide.
- **Source:** Watermarks in the Sand, https://arxiv.org/abs/2311.04378. Watermark Stealing in Large Language Models, https://arxiv.org/abs/2402.19361. Abstracts only.
- **Kind:** measured. Both peer-reviewed and both on research designs, not on Claude's or OpenAI's live systems. The last sentence is inference.
- **Current?** For images, a 2025 tool called UnMarker reported removing 79% of Google's SynthID marks. Google disputes that (https://spectrum.ieee.org/ai-watermark-remover).
- **Find on page:** "strong watermarking is impossible to achieve"; "for under $50 an attacker"

#### G3. Claude's text and files now carry machine-readable marks everywhere, because of a European rule
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: misinformation, eu, regulation, api, claude-app, claude-code, opus-4.6, sonnet-4.6, opus-4.5, sonnet-4.5, haiku-4.5
- **What it says:** Supported models mark all generated text in the apps, Claude Code, the API and the cloud partners. That covers every current model and older ones back to Opus 4.5, Sonnet 4.5, Haiku 4.5 and Opus 3. Files Claude makes carry signed origin records where the platform offers file creation. Anthropic says it marks worldwide because it has no lasting way yet to limit marking to the EU. For developers: on the 4.5 and 4.6 models and Opus 3, changing temperature, top_p or top_k may lose the mark.
- **Source:** How Claude marks AI-generated content, https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content. How Claude's text watermarking works, https://www.anthropic.com/news/claude-text-watermark. Text watermark, https://platform.claude.com/docs/en/build-with-claude/text-watermark. All read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Live pages. The duty itself is in `EU and worldwide AI rules.md`, A3.
- **Find on page:** "Marking works everywhere you use Claude"; "durable way to scope it by region"; "the output might not carry the watermark"

#### G4. A Claude mark shows only that Claude may have handled the text, its absence shows nothing, and few people can check
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: misinformation, education, accuracy, eu
- **What it says:** The mark cannot tell Claude's own writing from its translating or heavily editing someone else's. Light proofreading may leave too little to detect. It can be missing from short passages and after heavy editing, and it is weak in code and factual text. It does not identify the user. Text detection is a private preview for groups such as regulators, media, researchers and schools, plus some companies checking their own output. Anyone can check a file's origin record with the free Claude Content Checker.
- **Source:** How Claude marks AI-generated content, https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content. How Claude's text watermarking works, https://www.anthropic.com/news/claude-text-watermark. Both read in full.
- **Kind:** documented. Anthropic on its own limits. It publishes no detection or false-alarm rates.
- **Current?** Access is said to be widening. Journalists found the checker unsure on 500 words and certain on 2,000: `EU and worldwide AI rules.md`, D3.
- **Find on page:** "Lack of a detected mark"; "Watermark detection is currently in private preview"

#### G5. OpenAI marks text by default only in the EU, and swapping a quarter of the words mostly defeats the mark
- **Track:** status: current | by: OpenAI | from: expert | published: 2026-10-05 | checked: 2026-12-28 | shelf: 120d | about: openai, eu, regulation, writing
- **What it says:** Since early December eligible ChatGPT and Codex text in the EU carries a watermark called textGrain. API customers must turn it on, and only approved experts get the detector. Set to a 1% false-alarm rate, it caught about 80% of 200-token passages and 95% of 400-token ones on subjects such as psychology, and far fewer on mathematics. On 400 tokens, replacing 10% of words with synonyms cut detection from about 92% to 66%, and replacing 25% cut it to 17%.
- **Source:** Our approach to EU text provenance rules, https://openai.com/index/eu-text-provenance/, with December updates. Read in full.
- **Kind:** documented. The maker testing its own system.
- **Current?** OpenAI says it will revisit the approach.
- **Find on page:** "reduced detection from about 92% to 66%"; "European Union now contain an invisible watermark"

#### G6. A preprint warns that a text watermark's real false-alarm rate can be well above the advertised one
- **Track:** status: current | by: Columbia and Carnegie Mellon (Nghi Dao, Zhiwei Steven Wu, Adam Block and others) | from: expert | published: 2026-11 | checked: 2026-12-28 | shelf: 120d | about: openai, google, accuracy, education
- **What it says:** Many designs promise 1% false alarms averaged over all possible secret keys, but a company uses one key, and some keys are unlucky. Tuning a detector on one kind of text also fails on another. The worst text case found was over 40% at an advertised 1%, for SynthID's main published detector on Python code after tuning on ordinary web text. On text like its tuning data it had no bad keys. OpenAI's textGrain and the simpler SynthID version had few bad keys on most kinds of text, though some textGrain keys gave over twice the advertised rate.
- **Source:** Are AI Watermarks Valid?, https://arxiv.org/html/2611.41706. Abstract, introduction and main results.
- **Kind:** measured. Unreviewed. They rebuilt textGrain themselves and tested no company's live detector or key. They suspect, but could not confirm, that Google uses the SynthID detector they tested.
- **Current?** New. It shows what can go wrong, not what Claude's or Gemini's marks do.
- **Find on page:** "can exceed 40%"; "fail to provide the intended FPR control"

#### G7. Content Credentials show who signed a file and whether it changed, not whether it is true, and they can be removed
- **Track:** status: current | by: Coalition for Content Provenance and Authenticity (C2PA); IEEE Spectrum (Matthew S. Smith) | from: outside | published: unknown | checked: 2026-12-28 | shelf: 365d | about: deepfakes, images, video, apple
- **What it says:** C2PA is the shared standard behind them. A camera or editing tool writes a record of how the file was made and signs it, so tampering shows. The standard's own guide says this does not tell you whether the content is accurate, and that the record can be stripped. Its answer is to add an invisible watermark or fingerprint that leads back to the stored record. C2PA has had security failures: one made Nikon cancel its certificates. Apple built its own system instead, an optional mode that signs photos inside the iPhone 18 Pro's main camera sensor.
- **Source:** C2PA Explainer 2.2, https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html. IEEE Spectrum, 19 September 2026, https://spectrum.ieee.org/apple-reference-image.
- **Kind:** documented. The standards body on its own design, and trade journalism.
- **Current?** Version 2.2 was read, and a later one may exist. A missing credential does not mean a file is fake.
- **Find on page:** "provenance information alone cannot tell you"; "forced Nikon to revoke all C2PA certifications"

#### G8. Social platforms labelled a third of the deepfakes that experts judged high-risk
- **Track:** status: current | by: Maastricht University and others (Bram Rijsbosch, Konrad Kollnig and others) | from: expert | published: 2026-09-29 | checked: 2026-12-28 | shelf: 120d | about: deepfakes, images, video, eu, meta, google, xai
- **What it says:** On Instagram, TikTok, X and YouTube, 14 of 43 such deepfakes (33%) carried a platform label. The researchers also uploaded AI files that mostly carried standard origin signals, and 36 of 59 (61%) were labelled: Instagram 14 of 17, YouTube 5 of 8, TikTok 10 of 17, X 7 of 17. Most signals were gone from the downloaded copies, except those that OpenAI's and Google's own checking tools could still read. Labelling looks better than in earlier audits, though their methods differ.
- **Source:** Drowning in AI Slop, https://arxiv.org/html/2609.38571v1. Abstract and results.
- **Kind:** measured. Not yet peer-reviewed, with small counts per platform. Posts collected in late August 2026, uploads tested on 21 September.
- **Current?** Platforms change this often.
- **Find on page:** "14 out of 43, or 33%"; "labelled 36 of the 59 uploads"

### H. Junk content

#### H1. In July 2026, 10% of English web pages showed AI writing, and over a third of those published since ChatGPT
- **Track:** status: current | by: Pew Research Center | from: outside | published: 2026-08-20 | checked: 2026-12-28 | shelf: 120d | about: writing, data, adoption
- **What it says:** Pew ran an open detector over nearly half a million pages sampled from a public web archive over five years. It counts pages written or substantially edited by AI. In 2026 samples the share was about 9% on .com sites, 4.6% on .org and around 1% on .edu and .gov.
- **Source:** How Much of the Internet Is Written With AI?, https://www.pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/. Read, with its method page.
- **Kind:** measured. One detector, which also flagged about 1% of pages from before ChatGPT. It counts pages, not readers, and says nothing about quality.
- **Current?** Still rising when measured. A different method puts it at about 24% of crawlable pages by August 2026: `Pretraining, data and scaling laws.md`, D2.
- **Find on page:** "over one-third of pages published after ChatGPT"

#### H2. About half of new English web articles are mainly AI-written, and that share has stopped rising
- **Track:** status: current | by: Graphite (José Luis Paredes and others) | from: outside | published: 2026-05-15 | checked: 2026-12-28 | shelf: 120d | about: misinformation, writing, search
- **What it says:** Averaging three detectors over 55,400 pages, Graphite put the share at 50.9% in late 2025 and 49.9% in early 2026. It had been near 50% since early 2025. The count covers only articles and list-style posts. Graphite says such articles largely do not show up in Google or ChatGPT.
- **Source:** AI Now Writes as Many Online Articles as Humans, https://graphite.io/research/ai-now-writes-as-many-online-articles-as-humans-do. Main results and method.
- **Kind:** measured. A search-marketing company, relying on detectors.
- **Current?** Data to March 2026. It counts only new articles, so it is higher than Pew's figure.
- **Find on page:** "plateaued at roughly 50%"

#### H3. New websites grew more AI-written without a measurable rise in false claims, though most people assumed one
- **Track:** status: current | by: Imperial College London, Stanford and the Internet Archive | from: expert | published: 2026-04 | checked: 2026-12-28 | shelf: 365d | about: misinformation, data, pretraining, accuracy
- **What it says:** About 35% of new English websites were AI-written or AI-assisted by mid-2025. Sites with more AI text were more alike in meaning. The share of checked claims that were false did not rise with the AI share. About three quarters of people surveyed leaned towards believing it had.
- **Source:** The Impact of AI-Generated Text on the Internet, https://arxiv.org/html/2604.26965. Abstract, accuracy results and discussion.
- **Kind:** measured. Preprint, one detector. Finding no link does not prove there is none.
- **Current?** Data end in May 2025.
- **Find on page:** "roughly 35% of newly published websites"

## Not covered

- **Effect on votes.** No study measures whether AI ads, fakes or campaign chatbots changed turnout or votes in 2026.
- **Campaigns run by governments,** including Russian and Iranian ones. They belong in a file on misuse that is not written yet.
- **Elections outside the US.** Only Slovakia is touched, and the persuasion tests in Canada and Poland.
- **How much junk video platforms show.** The only count found was a year old, from a company that sells video software and tested one new account.
- **Voice.** Nothing here measures how well AI phone calls persuade.
- **Independent tests of Claude's or Google's live text detectors.** None were found beyond the journalists' trial cited in G4.
- **People spotting deepfakes, overall.** A 2024 pooled study of 56 experiments reportedly puts it near 55%. Its page refused to open, so it is not used.
- **The full reports** behind D4, C6 and the outside tests in E2. Only news accounts, a press release or Anthropic's summary were read.
