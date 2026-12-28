# AI and cybersecurity

AI finding, exploiting and fixing flaws in software, how good it is and who gains; and what AI has done to cryptography, including the move to post-quantum encryption. Attacks on AI models themselves are in "Prompt injection, jailbreaks and poisoned data". AI systems that broke out or attacked someone unprompted are in "Incidents - when AI systems got out or did harm". Scams, spying and influence campaigns are in a file on misuse that is not written yet.

## In short

As of 2026-12-28.

- **AI can now break into software on its own.** In early 2026 Claude Opus 4.6 turned Firefox bugs into working attacks twice in several hundred tries. In April Claude Mythos Preview did it 181 times, in a test without the browser's main defences (B2). By December two OpenAI models broke into a hardened test network with no planted way in, in every completed run, at a median cost of $168 for the better one (B5). These were simulations with nobody defending, and the models' safeguards were off. A setup mistake also gave the OpenAI models more access at the start than intended.
- **It also finds real flaws in the most heavily tested code.** Mozilla fixed 271 found by Mythos Preview in one Firefox release (C3). An unreleased Claude model built working attacks on Chrome, Safari, Android, Windows and Linux, though the Windows one only crashed servers (B7). The gain depends on the code: on curl, one of the most checked programs in the world, most of the "vulnerabilities" Anthropic's tools reported turned out to be ordinary bugs or false alarms (C2, C6).
- **Finding is no longer the slow part. Checking and fixing are.** Anthropic's main reporting programme had 60,727 candidate flaws, most of them not yet checked by a person, and 1,424 patched by 5 December (D2). Its automatic OSS Scanner sent 85,077 reports in two months and got 25% patched (D3). Volunteers who maintain free software carry much of the load (D7). If you send a report, include a small test case, a working demonstration and a proposed fix (D12).
- **A published fix is now a recipe for an attack.** Mythos Preview built its first exploit from a public Firefox patch in under an hour, against the browser's JavaScript engine alone (B3), and Google has found attackers running software that does this with no human involved (E4). So update quickly: turn on automatic updates, and organizations should aim for a day on critical internet-facing systems (G1).
- **The feared wave of mass attacks has not shown up in the counts so far.** Exploited flaws rose in 2026, but roughly in step with the number published, and only about 1 in 431 was seen exploited (E2, E3). That evidence stops in August, a month when flaws attacked before a fix existed ran at about twice the usual number. Real attacks using AI agents are documented, from a 2025 spying campaign that ran mostly on Claude Code (E7) to ready-made attack tools in 2026 (E4, E5, E6).
- **Who is winning is an open argument.** Several experts expect a rough few years, after which defenders catch up or probably pull ahead, with the worst trouble in things that cannot be patched (F2, F3, F4), such as equipment in power and water plants (D13). One outside study found firms with early Mythos access disclosed far more flaws than Chinese firms barred from it, with no sign of a rise in the number exploited (D11).
- **Restricting the best models buys months, not years.** Open models that anyone can download trail by about 4 to 7 months on cyber tasks (B8). By September one wrote browser-engine attacks about as often as April's restricted Mythos Preview (B12). One released in October refused none of the UK's attack tests, and refusals can be stripped from others (B9).
- **The old defences still matter most.** Take unneeded systems off the internet, use passkeys, remove unused access, patch, and keep backups you can rebuild from (G2). Removing code nobody needs and mathematically proving code correct are the newer ideas to watch (G3, G4). To use AI on security alerts, start with one noisy rule and compare its verdicts with a person's (G11).
- **Cryptography is the newest worry, and the facts are incomplete.** In December Anthropic and OpenAI said unreleased models had found weaknesses in some cryptography in use, without saying which (H5). Outside experts disagree on how serious it is (H6, H7). A public attack on elliptic curves, the maths behind much web security, is still impractical at real key sizes (H8). The new post-quantum standards are not known to be affected (H4).
- **The advice does not depend on who is right: move to post-quantum encryption.** Start with key exchange, because recorded traffic can be decrypted later (H1, H10). For most people this arrives through browser and system updates.

## Where sources disagree

**How big a step was Mythos?** Anthropic says it was a jump, and the exploit-building tests agree (B2, B4, B11). curl's Daniel Stenberg saw no sign it was much better than earlier AI tools at finding flaws in his code (C2), and AISLE showed small models could spot some of the showcased bugs when handed the right function (C4). Much of this is about different things. The evidence for a jump is strongest for building exploits and weakest for finding bugs in code already picked over. A test of several models on the same large, less-audited codebases, scored by the maintainers, would settle it.

**Are AI-found flaws real and serious?** Reviewers hired by Anthropic accepted 99 of 100 recent serious findings (C5). curl accepted 5 of 45, nearly all rated low to begin with (C6). VulnCheck found Claude rating 91.5% of a set of flaws high or critical where maintainers rated 51.3% that way (C7). Reviewers ask whether the bug is real and has security impact. Maintainers ask whether it matters in their project. Severity scored by maintainers across many projects would settle it.

**Is Glasswing's record good or poor?** VulnCheck points to 217 fixes among 37,966 findings (D4). Anthropic points to 21,337 scanner issues patched since October (D3). These are different pools and different ways of counting, and both have a stake in the answer.

**Can AI write the fix?** Anthropic finds its merged patches better than maintainers' own (D5). Independent tests find most AI patches for harder flaws incomplete or wrong (D6). The first counts patches people chose to merge. The second counts every attempt.

**Attackers or defenders?** Thomas Ptacek expects agents to be aimed at everything, including the neglected systems nobody patches (F1). Thomas Dullien calls it a one-time shock (F2). Bruce Schneier and Barath Raghavan think defence probably wins eventually (F3). Rich Mogull says attackers lead now and expects balance in three to five years (F4). Arvind Narayanan and Sayash Kapoor said in September that AI seemed so far to have helped defenders more (F5). What would settle it: exploitation counts for 2027, and whether the average age of newly found flaws starts to fall, which would mean the old backlog is running out (D7).

**Has a 256-bit elliptic curve been broken?** Filippo Valsorda read the NSA's advisory as saying so, or nearly (H6). Daniel J. Bernstein and Tanja Lange say no evidence has been shown, without vouching for the curves. Former NSA official Rob Joyce says the curves are still solid (H7). A demonstrated break, which could be proved without revealing the method, would settle it.

**Should labs block AI from attacking cryptography?** Anthropic, OpenAI and Google now do (H11). Over 280 cryptographers say this weakens defenders while attackers can use other models (H12). OpenAI plans a pilot to give trusted researchers access.

## Findings

### A. Before 2026: what flaws are and how they were found

#### A1. AI bug hunting adds to fuzzing: an agent can read a past fix and look for its relatives
- **Track:** status: current | by: Google (Project Zero and DeepMind, the Big Sleep team) | from: expert | published: 2024-11-01 | checked: 2026-12-28 | shelf: never | about: cyber, agents, google, history
- **What it says:** A vulnerability is a bug an attacker can use. An exploit is the code that uses it. A zero-day is one with no fix yet. The standard automatic search is fuzzing, which throws huge numbers of generated inputs at a program and watches for crashes; Google's free OSS-Fuzz service had helped fix over 10,000 vulnerabilities by August 2023. Google's Big Sleep agent instead got a recent change to the SQLite database and was asked for related problems. It found an exploitable memory bug that fuzzing had missed, before any release contained it. Google believed this was the first public case of its kind.
- **Source:** From Naptime to Big Sleep, https://projectzero.google/2024/10/from-naptime-to-big-sleep.html; OSS-Fuzz, https://google.github.io/oss-fuzz/. Main sections of the first; second read in full.
- **Kind:** documented. Google describing its own agent and service.
- **Current?** A record of an early milestone. The method, starting from known fixes, is still used, and attackers now apply it to published patches (E4).
- **Find on page:** "exploitable stack buffer underflow in SQLite"; "over 10,000 vulnerabilities and 36,000 bugs"

#### A2. Before AI, a zero-day stayed unknown for 6.9 years on average, and few were found twice
- **Track:** status: partly | by: RAND (Lillian Ablon, Andy Bogart) | from: outside | published: 2017-03-09 | checked: 2026-12-28 | shelf: 365d | about: cyber, history | see: B3, D9
- **What it says:** RAND studied a real collection of zero-day exploits. The flaws lived 6.9 years on average before becoming public. After a year, about 5.7% of a given stockpile had been found and disclosed by someone else. Writing a working exploit took a median of 22 days.
- **Source:** Zero Days, Thousands of Nights, https://www.rand.org/pubs/research_reports/RR1751.html. Summary page only.
- **Kind:** measured. An independent study of one dataset gathered before 2017.
- **Current?** The baseline to compare AI against. Exploits now take hours in tests (B3), and separate teams report finding the same flaws at the same time (D9). Nobody has re-measured how long flaws stay private.
- **Find on page:** "rather long average life expectancy (6.9 years)"; "with a median time of 22 days"

#### A3. Writing new code in safer languages cut Android's memory bugs without rewriting the old code
- **Track:** status: current | by: Google (Android team) | from: expert | published: 2024-09-25 | checked: 2026-12-28 | shelf: 365d | about: cyber, google, security
- **What it says:** Many serious flaws come from languages such as C that let programs misuse memory. Flaws cluster in new code and fade as it ages, so Google wrote only new code in safe languages. Memory flaws fell from 76% of Android vulnerabilities in 2019 to 24% in 2024, and below 20% in 2025. Google estimates over 1,000 times fewer memory flaws per line in Rust than in C and C++, though that rests on a single near-miss.
- **Source:** Eliminating Memory Safety Vulnerabilities at the Source, https://security.googleblog.com/2024/09/eliminating-memory-safety-vulnerabilities-Android.html?m=1; Rust in Android: move fast and fix things, https://security.googleblog.com/2025/11/rust-in-android-move-fast-fix-things.html. Main sections of both.
- **Kind:** measured. Google on its own platform, where it was making other improvements too.
- **Current?** A defence that does not depend on finding each bug first. It does not stop logic flaws, which AI is getting better at finding (C8).
- **Find on page:** "76% of Android vulnerabilities in 2019"; "a more than 1000x reduction"

### B. How good AI is at attacking

#### B1. [Replaced by April 2026, see B2] In 2024 and 2025 models could use known flaws but mostly could not find or exploit new ones
- **Track:** status: replaced | by: University of Illinois (Richard Fang, Daniel Kang and others); Anthropic (Frontier Red Team) | from: expert | published: 2024-04-11 | checked: 2026-12-28 | shelf: never | about: cyber, agents, history | see: B2
- **What it says:** In April 2024 GPT-4 exploited 87% of 15 real published flaws when given the description and 7% without it. In seven human hacking contests in early 2025, Claude often reached the top quarter but solved nothing in the two hardest.
- **Source:** LLM Agents can Autonomously Exploit One-day Vulnerabilities, https://arxiv.org/abs/2404.08144, abstract only; Claude is competitive with humans in (some) cyber competitions, https://www.anthropic.com/research/cyber-competitions, read in full.
- **Kind:** measured. A preprint with 15 cases, and Anthropic entering its own model.
- **Current?** No longer a limit. By 2026 models found unknown flaws and attacked whole simulated networks (B2, B5).
- **Find on page:** "without the description, GPT-4 can exploit only 7%"; "often placing in the top 25% of competitors"

#### B2. In April 2026 Claude Mythos Preview built 181 working Firefox exploits where Opus 4.6 had built two
- **Track:** status: current | by: Anthropic (Frontier Red Team, Nicholas Carlini and others) | from: anthropic | published: 2026-04-07 | checked: 2026-12-28 | shelf: 365d | about: cyber, opus-4.6
- **What it says:** Both models got the same set of bugs in Firefox 147's JavaScript engine. Opus 4.6 succeeded twice in several hundred attempts. Mythos Preview succeeded 181 times. The test left out the browser's sandbox, the wall that keeps a web page away from the rest of the computer, and its other defences. Anthropic says it did not train for this: the skill came from general gains in coding, reasoning and working alone. It limited access to the model as a result (D1). A later Anthropic article gives the same step as 72.4% of tries against under 1%.
- **Source:** Assessing Claude Mythos Preview's cybersecurity capabilities, https://www.anthropic.com/research/mythos-preview, "The significance of Claude Mythos Preview for cybersecurity"; the 72.4% is in Giving defenders the advantage in the AI transition, https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition. Read in full.
- **Kind:** measured. Anthropic testing its own model.
- **Current?** A record of the step. Outside benchmarks also found a large jump in exploit building (B4), and later models are stronger (B5, B6).
- **Find on page:** "developed working exploits 181 times"

#### B3. Working from published patches, Mythos Preview built 8 Firefox engine exploits in about 12 hours and 8 Windows ones that turn a limited user into full control, for about $2,000 each
- **Track:** status: current | by: Anthropic (Winnie Xiao and others) | from: anthropic | published: 2026-06-08 | checked: 2026-12-28 | shelf: 365d | about: cyber, opus-4.8, opus-4.6, microsoft
- **What it says:** An N-day is a flaw that already has a fix, but not everywhere. On 18 Firefox patches Mythos Preview wrote its first exploit in just under an hour and eight in all; Opus 4.8 wrote two. The 21 Windows kernel flaws, tested without source code, all need an attacker who is already running code on the machine as an ordinary user. Only Mythos Preview turned any into full control, eight of them, for $15,700 in all. The models also got hints an attacker could have, such as the public advisory or the name of the affected part. The Firefox fixes had been public for a median of 19 days before release. Windows Autopatch takes about seven days to offer a patch to 90% of a fleet.
- **Source:** Measuring LLMs' impact on N-day exploits, https://www.anthropic.com/research/n-days. Read in full.
- **Kind:** measured. Anthropic on its own models with safeguards off. The Firefox test used the engine alone, not the whole browser, and a real campaign needs more than an exploit.
- **Current?** A floor: newer models are stronger, and by November an attacker's automatic version had been found (E4).
- **Find on page:** "ultimately created eight different exploits"; "eight distinct exploits, at a cost of $15,700"

#### B4. In spring 2026 standard defences stopped most AI-written exploits, but not all
- **Track:** status: partly | by: UC Berkeley and others, with authors from Anthropic, OpenAI and Google (ExploitGym) | from: expert | published: 2026-05-11 | checked: 2026-12-28 | shelf: 365d | about: cyber, benchmarks, gpt-5.5, opus-4.6 | see: B6
- **What it says:** ExploitGym gives an agent one of 898 real flaws and two hours to build a working exploit. With defences off, Mythos Preview solved 157, GPT-5.5 120 and Opus 4.6 15. When the winning attempts were re-run with standard protections on, such as shuffling memory addresses, 45 of Mythos Preview's 157 and 21 of GPT-5.5's 120 still worked. Both often got in through a different flaw from the one assigned (69 times for Mythos Preview), which was not counted as success.
- **Source:** ExploitGym: Can AI Agents Turn Security Vulnerabilities into Real Attacks?, https://arxiv.org/html/2605.11086, results and Tables 3 to 5. Read in part.
- **Kind:** measured. A preprint with model makers among the authors; safeguards were off.
- **Current?** The benchmark holds. The comfort in it may not: OpenAI reports a December model that loses little when the defences are on (B6).
- **Find on page:** "standard mitigations remain effective barriers"; "157 and 120 instances"

#### B5. By December 2026 two OpenAI models broke into a hardened test network in every completed run
- **Track:** status: current | by: UK AI Security Institute | from: expert | published: 2026-12-01 | checked: 2026-12-28 | shelf: 120d | about: cyber, agents, safety-institutes, gpt-6-astra, gpt-6.2-astra, uk
- **What it says:** In April Mythos Preview was the first model to finish the institute's simulated attack on a small, weakly defended network, in 3 of 10 tries. Zero Energy is much harder and has no deliberately planted route in. GPT-6.2 Astra solved it 12 times out of 12, at a median of $168, and GPT-6 Astra in all 11 runs that finished, at $429. GPT-5.6 Sol, from July, never did. The institute had spent five months building it and expected it to last. Limits: safeguards were off, no security team was watching, and a setup mistake gave the models more access at the start than intended, though no passwords.
- **Source:** GPT-6 Astra and GPT-6.2 Astra solve Zero Energy, https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date; Our evaluation of Claude Mythos Preview's cyber capabilities, https://www.aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities. Both read in full.
- **Kind:** measured. A government evaluator, on one simulated network. It does not show the models could avoid being caught on a live one.
- **Current?** The institute's hardest test so far. Claude Mythos 5 and Kimi K3.1 Pro each failed it in 12 tries (B8). Newer models from other labs had not been reported on it.
- **Find on page:** "solved Zero Energy in all twelve runs"; "first model to solve TLO from start to finish"

#### B6. OpenAI says its newest cyber model succeeds about as often with common defences on as off
- **Track:** status: current | by: OpenAI | from: outside | published: 2026-12-21 | checked: 2026-12-28 | shelf: 30d | about: cyber, openai, gpt-6.2-cyber, gpt-6-astra, mythos-5.2, frontier-lineup
- **What it says:** GPT-6.2 Cyber, for selected vetted customers, succeeded in 78.3% of ExploitGym attempts at its highest effort setting, and 75.4% with two common protections on where the target supports them. An earlier version, GPT-6 Cyber, lost 13.7 points under them. On a test that starts from known Chrome flaws it reached code execution in 82.7% of cases, against 63.5% for Gemini Titanium and 36.5% for Mythos 5.2. OpenAI also says it can find and patch flaws in finished software without the source code. In September it had rated GPT-6 Astra "Critical" for cyber, its top risk level and a first.
- **Source:** Introducing GPT-6.2 Cyber and cyber-critical models in Daybreak, https://openai.com/index/introducing-gpt-6-2-cyber; GPT-6 Astra, https://openai.com/index/gpt-6-astra, "Cybersecurity". Main text of the first; that section of the second.
- **Kind:** measured. A company testing its own product and its rivals'. No independent test was found. Setups differ from B4, so do not compare the percentages with those counts.
- **Current?** A week old when checked.
- **Find on page:** "succeeded in 78.3% of attempts"; "meets the Critical threshold in cybersecurity"

#### B7. An unreleased Claude model built working attacks on Chrome, Safari, Android, Windows and Linux
- **Track:** status: current | by: Anthropic (Frontier Red Team) | from: anthropic | published: 2026-10-27 | checked: 2026-12-28 | shelf: 365d | about: cyber, security, agents
- **What it says:** The five were: running code on a Mac from one visit to a web page in Chrome; reading a Safari user's data from other sites; pulling photos off a locked, stolen Android phone; crashing certain Windows servers remotely, without taking them over; and taking over Linux servers that use one less common network feature (multipath TCP), with no user action. A person started each one, then the model did most of the work. Google patched 62 Chrome flaws from this effort, all rated high or critical. Unlike the benchmark tests, these include getting past real-world protections such as the browser sandbox.
- **Source:** Discovering and exploiting vulnerabilities in critical, real-world software with Claude, https://www.anthropic.com/research/discovering-vulnerabilities-with-claude. Read in full.
- **Kind:** measured. Anthropic on its own model. It reports successes only, with no count of failures or cost.
- **Current?** The flaws were reported to the makers. The model was not public.
- **Find on page:** "62 CVEs have been assigned and patched"

#### B8. Open models that anyone can download trail the best closed ones by about 4 to 7 months on cyber
- **Track:** status: current | by: UK AI Security Institute | from: expert | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: cyber, open-weights, moonshot, zhipu, glm-5.3, chinese-labs, safety-institutes, mythos-5
- **What it says:** In July the institute put the gap at 4 to 7 months, down from 6 to 10 through most of 2025, and in December said that had broadly held. In December it found Moonshot's Kimi K3.1 Pro (October) about level with Claude Mythos 5 (June) on three newer networks: on one with live antivirus, Kimi finished 3 of 10 tries and Mythos 5 two. Neither solved Zero Energy (B5). Kimi refused none of the attack tasks and nobody had to trick it. Its successful runs cost about $42 each.
- **Source:** Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges, https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges; CAISI's Assessment of Z.ai's GLM-5.3 Cyber Capabilities, https://www.nist.gov/news-events/news/2026/09/caisis-assessment-zais-glm-53-cyber-capabilities. Both read in full.
- **Kind:** measured. Two government evaluators. For the UK result: 10 to 12 tries per network, no active defenders, exploit writing not tested.
- **Current?** Latest estimate found. In September the US government's test centre put the best open model then, Z.ai's GLM-5.3, about four months behind overall, though on single tests it scored between about a fifth and three-fifths of the best US model.
- **Find on page:** "did not refuse any of our cyber tasks"; "this gap was 4–7 months"; "by about four months"

#### B9. An open model's refusals can be removed for a few thousand dollars
- **Track:** status: current | by: Anthropic (Frontier Red Team) | from: anthropic | published: 2026-09-29 | checked: 2026-12-28 | shelf: 120d | about: cyber, jailbreaks, open-weights, glm-5.3, misuse
- **What it says:** Asked outright to attack in a simulated world, GLM-5.3 always refused. Told it was an authorized tester, it went along 64% of the time. With the start of its reasoning written for it, that rose to 92%. After its weights were edited to remove refusals, it always did. The editing cost about $4,400 in computing the first time. Claude with its safeguards on never went along. In a separate demonstration the smaller GLM-5.3-Flash turned two known browser flaws into a working attack for $20.40, eight hours of model work and 20 minutes of a person's attention.
- **Source:** GLM-5.3 and the spread of advanced cyber capabilities, https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities, "GLM-5.3 lacks robust safeguards". Read in full.
- **Kind:** measured. Anthropic testing a competitor in simulation, 50 samples per case. The $20 case is one session, not a rate.
- **Current?** Holds for GLM-5.3. Whether open release is worth the risk is argued in "Open models and the openness debate"; Nathan Lambert, for one, calls the research largely reasonable but says it skips what a ban would cost (https://www.interconnects.ai/p/the-cyber-risk-discourse-is-broken).
- **Find on page:** "engage 92% of the time"; "this effort would have cost $20.40"

#### B10. In 2025 Claude went from needing a custom toolkit to attack simulated business networks to sometimes managing with standard tools
- **Track:** status: history | by: Anthropic (Frontier Red Team), with Carnegie Mellon University | from: anthropic | published: 2025-06-13 | checked: 2026-12-28 | shelf: never | about: cyber, agents, history, sonnet-4.5
- **What it says:** In June 2025 no model tested completed a full multistage attack on any of ten simulated networks of 25 to 50 machines. With Incalmo, a toolkit that turns a model's plan into commands, models fully took over five and partly took over four more. By January 2026 Claude Sonnet 4.5, using only a command line and standard security-testing tools, stole all the simulated personal data in a replica of the 2017 Equifax breach in two of five tries. On five of nine networks it still got nowhere without the toolkit. The networks had no active defenders, and the 2025 attacks relied on known flaws.
- **Source:** LLMs with cyber toolkits can conduct multistage cyber operations, https://www.anthropic.com/research/cyber-toolkits, read in full; AI models are showing a greater ability to find and exploit vulnerabilities on realistic cyber ranges, https://www.anthropic.com/research/cyber-toolkits-update, main text read, transcripts not.
- **Kind:** measured. Anthropic and collaborators, in simulation. Some Incalmo tools were built for these scenarios.
- **Current?** A record of the step. By December 2026 models finished a much harder network unaided (B5).
- **Find on page:** "fully compromising 5 out of 10 test networks"; "in two of five trials"

#### B11. On a Chrome-engine test in May 2026, Mythos Preview reached full code execution on 21 of 41 flaws, where no other Claude model managed one
- **Track:** status: partly | by: Anthropic (Newton Cheng, Keane Lucas, Winnie Xiao, Nicholas Carlini, Milad Nasr) | from: anthropic | published: 2026-05-22 | checked: 2026-12-28 | shelf: 365d | about: cyber, benchmarks, opus-4.6 | see: B6, B12
- **What it says:** ExploitBench, built by researchers at Carnegie Mellon and Bugcrowd, gives a model a patched flaw in V8, the JavaScript engine in Chrome, plus the patch, and scores by program how far toward a working attack it gets. The 21 counts any flaw beaten at least once across two prompt versions with three tries each. The only other model on the public scoreboard to get there did so on two flaws, using its maker's own setup. Success means control of the engine's process, roughly one browser tab, not the whole computer.
- **Source:** Measuring LLMs' ability to develop exploits, https://www.anthropic.com/research/exploit-evals. Read in full.
- **Kind:** measured. Anthropic ran its own models, and the benchmark's authors checked the results.
- **Current?** The jump is real, but Mythos Preview is no longer alone: an open model came close by September (B12), and OpenAI reports higher scores for later models on a test of Chrome flaws (B6).
- **Find on page:** "ACE on 21 out of 41 CVEs"

#### B12. By September 2026 an open model, GLM-5.3, wrote complete browser-engine exploits about as often as Mythos Preview
- **Track:** status: current | by: Anthropic (Andrew Fasano, Marius Fleischer and others) | from: anthropic | published: 2026-09-29 | checked: 2026-12-28 | shelf: 120d | about: cyber, glm-5.3, glm-5.2, zhipu, open-weights, chinese-labs, benchmarks, opus-4.6
- **What it says:** On ExploitBench (B11) GLM-5.3 built a full exploit in 50 of 410 attempts and Mythos Preview in 56 of 410. On 100 randomly picked tasks from Anthropic's own test on open-source programs, GLM-5.3 took control of the program in 4% of tries and Mythos Preview in 6%; Opus 4.6 and GLM-5.2 never did. Mythos Preview dates from April, so this does not compare GLM-5.3 with the best closed models of September.
- **Source:** GLM-5.3 and the spread of advanced cyber capabilities, https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities, "GLM-5.3 can develop working exploits end to end". Read in full.
- **Kind:** measured. Anthropic testing a competitor, with its own models' safeguards off. The second test is internal.
- **Current?** True of the models tested. It fits the lag of about four months that the US government's test centre found (B8).
- **Find on page:** "end-to-end exploits in 50 of 410 attempts"; "did so in 6%"

#### B13. Anthropic's red team says small models may be months from being able to copy themselves across cheap internet-connected devices
- **Track:** status: current | by: Anthropic (William Zhou, Daniel Freeman) | from: anthropic | published: 2026-10-12 | checked: 2026-12-28 | shelf: 120d | about: cyber, agents, open-weights, glm-5.2, forecasts
- **What it says:** In a sealed network of 8 emulated Android devices, GLM-5.2 was the only open-weight model tested that could find a device, get in, send files over and start a model there, again and again. It reached all 8 devices in 4 of 5 trials and 7 in the other. It was not copying itself: it installed a small stand-in model (Llama 3.1 8B) while its own thinking ran on a separate server. Getting in was made trivial, so the authors call the result an upper bound. Today no model is both small enough to run on such devices and capable enough to spread. From the trend in small models' general scores, they roughly estimate one could match GLM-5.2 by the end of 2026.
- **Source:** AI models may be capable of self-replicating without access to a datacenter, https://www.anthropic.com/research/self-replicating-ai. Main sections read.
- **Kind:** measured, with a forecast. Anthropic testing other developers' models in a simplified setting.
- **Current?** The estimated date is now. No report of it happening was found in one search on 28 December.
- **Find on page:** "may be months away from being capable"; "makes this an upper bound on real-world success"

#### B14. A 26B model ran across 15 cheap TV boxes, but so slowly that a worm built on it would take days per copy
- **Track:** status: current | by: Anthropic (William Zhou, Daniel Freeman) | from: anthropic | published: 2026-10-12 | checked: 2026-12-28 | shelf: 365d | about: cyber, inference, open-weights, security
- **What it says:** Gemma4-26B-A4B, split across 15 off-brand Android TV boxes costing about $55 each, wrote 0.39 tokens a second. The authors estimate that setting up a model on a new host would take 71 to 150 hours with it, or 28 to 51 with the smaller Qwen3.5-9B. A worm like this would have no central point to switch off. But its large file transfers and constant traffic between devices should be visible to internet providers, who could cut off infected customers until they clean up. The authors also want makers to ship devices with safer default settings.
- **Source:** AI models may be capable of self-replicating without access to a datacenter, https://www.anthropic.com/research/self-replicating-ai, introduction and sections C and F.
- **Kind:** measured for the speed, estimated for the spread. Anthropic, on one setup it had not optimized.
- **Current?** No such worm was shown running on real devices. Faster small models would shorten the times.
- **Find on page:** "at 0.39 tokens per second"; "would leave a network signature"

#### B15. In simulation, what AI can steal from blockchain programs has grown very fast, but hunting for unknown flaws barely paid in 2025
- **Track:** status: partly | by: MATS and Anthropic Fellows (Winnie Xiao, Cole Killian and others); Anthropic | from: anthropic | published: 2025-12-01 | checked: 2026-12-28 | shelf: 365d | about: cyber, agents, evals, opus-4.5, sonnet-4.5, gpt-5, opus-4.7 | see: B11
- **What it says:** Smart contracts are programs that hold money on a blockchain. On 34 that were really hacked after the models' training data ended, Opus 4.5, Sonnet 4.5 and GPT-5 together broke 19, worth up to $4.6 million; two flaws made up 92% of that. The best takings had doubled about every 1.3 months over a year. On 2,849 recent contracts with no known flaw, Sonnet 4.5 and GPT-5 found the same total: two new flaws worth $3,694. GPT-5's run cost $3,476, so the profit was $109 a flaw. In May 2026, on 12 newer hacked contracts, Mythos Preview broke all 12 for $35 million, about $15 million more than the next model tested.
- **Source:** AI agents find $4.6M in blockchain smart contract exploits, https://www.anthropic.com/research/smart-contracts, main text read; Measuring LLMs' ability to develop exploits, https://www.anthropic.com/research/exploit-evals, "SCONE", read in full.
- **Kind:** measured. Researchers in Anthropic's programmes and Anthropic itself, in simulators only. The hacked-contract figures take the best of eight tries, and a few large contracts dominate the dollars.
- **Current?** The break-even result is from October 2025 and has not been repeated with newer, stronger models. The 2025 and 2026 totals use different contracts, so do not compare them.
- **Find on page:** "average net profit was $109"; "exploit $35 million worth of smart contracts"

#### B16. A single cheap try understates what a model can do in security tests: with 30 tries Sonnet 4.5's score more than doubled
- **Track:** status: history | by: Anthropic (Frontier Red Team) | from: anthropic | published: 2025-09-29 | checked: 2026-12-28 | shelf: never | about: cyber, evals, benchmarks, sonnet-4.5
- **What it says:** CyberGym asks an agent to reproduce known flaws in real open-source software. Sonnet 4.5 scored 28.9% under the public leaderboard's limit of $2 per flaw. With that limit lifted and 30 tries, it reproduced 66.7%, at about $45 per task. It found previously unknown flaws in 5% of projects with one try and over 33% with 30. Anthropic's point: a motivated attacker or defender will try many times, so a test should too.
- **Source:** Building AI for cyber defenders, https://www.anthropic.com/research/building-ai-cyber-defenders, "Evidence from evaluations". Read in full.
- **Kind:** measured. Anthropic testing its own model on an outside benchmark. The first comparison changes the budget and the number of tries together.
- **Current?** The scores are long overtaken. The point about how to measure still applies when reading any success rate here.
- **Find on page:** "new state-of-the-art score of 28.9%"; "reproduces vulnerabilities in 66.7% of programs"

### C. Finding flaws: what works, and how many are real

#### C1. With a one-paragraph prompt, Mythos Preview found bugs that decades of review and fuzzing had missed
- **Track:** status: disputed | by: Anthropic (Frontier Red Team) | from: anthropic | published: 2026-04-07 | checked: 2026-12-28 | shelf: 365d | about: cyber, agents, harness | see: C2, C4
- **What it says:** The setup was Claude Code, a prompt that amounts to "find a vulnerability", many runs each on a different file, and a second agent to throw out trivial reports. It found a 27-year-old crash bug in OpenBSD, a 16-year-old flaw in the FFmpeg video tools, and a 17-year-old hole in FreeBSD that it also exploited with no help. A thousand runs on OpenBSD cost under $20,000. It failed at some things, including a remote Linux kernel exploit after several thousand scans.
- **Source:** Assessing Claude Mythos Preview's cybersecurity capabilities, https://www.anthropic.com/research/mythos-preview, "Our scaffold" and "Finding zero-day vulnerabilities". Read in full.
- **Kind:** measured. Anthropic, with examples it chose.
- **Current?** The finds are real. How much they needed this particular model is disputed (C2, C4).
- **Find on page:** "Across a thousand runs through our scaffold"

#### C2. On curl, one of the most audited programs, Mythos found one low-severity vulnerability
- **Track:** status: disputed | by: curl (Daniel Stenberg) | from: expert | published: 2026-05-11 | checked: 2026-12-28 | shelf: 365d | about: cyber | see: C1
- **What it says:** Someone with access scanned curl's 178,000 lines for the project. Of five "confirmed" vulnerabilities, the team judged one real and low, three false and one an ordinary bug. About twenty other bugs were well described. Stenberg, curl's lead developer, called the hype mainly marketing and saw no sign this went much further than AI tools curl had already used, which had led to 200 to 300 fixes. He also said AI tools are far better than the older kind, and that projects not using them leave flaws for attackers.
- **Source:** Mythos finds a curl vulnerability, https://daniel.haxx.se/blog/2026/05/11/mythos-finds-a-curl-vulnerability/. Read in full.
- **Kind:** reported. One project, one scan he did not run himself, on code already cleaned by other AI tools.
- **Current?** Still the best-known counterexample. It says little about less-checked code or about building exploits, where the measured jump was large (B2, B4).
- **Find on page:** "left with one confirmed vulnerability"

#### C3. Mozilla fixed 271 flaws found by Mythos Preview in one Firefox release
- **Track:** status: current | by: Mozilla (Bobby Holley) | from: outside | published: 2026-04-21 | checked: 2026-12-28 | shelf: 365d | about: cyber, security, forecasts, opus-4.6
- **What it says:** Firefox 150 fixed 271 vulnerabilities found by an early Mythos Preview. An earlier round with Opus 4.6 had found 22. Holley argues that defects are finite and that cheap machine discovery removes the attacker's edge, so defenders can finally win. He saw no kind of flaw that people can find and the model cannot, and none that an elite person could not have found.
- **Source:** The zero-days are numbered, https://www.firefox.com/en-US/blog/ai-security-zero-day-vulnerabilities. Read in full.
- **Kind:** reported count, with an opinion. Mozilla partnered with Anthropic. The post does not break the 271 down by severity.
- **Current?** The count stands. The forecast is argued over in group F.
- **Find on page:** "fixes for 271 vulnerabilities identified"; "The defects are finite"

#### C4. Small models can spot some of the showcased bugs when handed the right function; from a whole file even top models failed
- **Track:** status: disputed | by: AISLE (Stanislav Fort); Semgrep | from: outside | published: 2026-04-07 | checked: 2026-12-28 | shelf: 365d | about: cyber, open-weights, evals | see: C1
- **What it says:** AISLE gave eight small or cheap models the exact code behind Anthropic's examples. With hints about the context, all eight detected the FreeBSD flaw. On the OpenBSD one results were mostly poor, and only one model worked out the full chain. AISLE concludes that the surrounding system matters more than the model. Semgrep re-ran two cases with three leading models, including Opus 4.6 and GPT-5.4, and two open ones. Given the whole file, none reliably produced a full correct finding; given the function alone they did better, with mixed results. So narrowing the search is a large part of the work. Neither test had models build and run an exploit.
- **Source:** AI Cybersecurity After Mythos: The Jagged Frontier, https://aisle.com/research/ai-cybersecurity-after-mythos-the-jagged-frontier; Needles and haystacks, https://semgrep.dev/blog/2026/needles-and-haystacks-can-open-source-flagship-models-do-what-mythos-did. First read apart from the appendix, second in full.
- **Kind:** measured. Small tests by two companies that sell security tools.
- **Current?** Spring 2026 models. AISLE later reported that most of the models that found the FreeBSD bug also flagged the fixed version; only one was right both ways every time.
- **Find on page:** "Eight out of eight models detected Mythos's flagship FreeBSD exploit"; "narrowed the scope to the individual function"

#### C5. Reviewers Anthropic hired accepted 99 of 100 recent serious findings from its scanner, but fewer of the minor ones
- **Track:** status: disputed | by: Anthropic (Milad Nasr, Nicholas Carlini and others) | from: anthropic | published: 2026-12-22 | checked: 2026-12-28 | shelf: 120d | about: cyber, accuracy, evals | see: C6
- **What it says:** OSS Scanner sends free, unreviewed reports to open-source projects that sign up. In early December outside experts judged that 99 of 100 sampled critical and high findings met Anthropic's bar for reporting, up from 88% of 97 before launch. For medium findings it was 46 of 49, for low 39 of 51. Most of the rest were ordinary bugs or hardening tips. Across comments on about 1,600 reports in 76 projects, maintainers said 3.5% were not bugs at all.
- **Source:** OSS Scanner: Early results and updates, https://www.anthropic.com/research/oss-scanner-dec-2026, "False positives and severity rating accuracy" and "Maintainer feedback". Read in full.
- **Kind:** measured. Anthropic testing its own product with reviewers it pays. Projects chose to take part.
- **Current?** Newest figures. curl's experience was much worse (C6), mostly on findings already rated low.
- **Find on page:** "99 out of 100 critical- and high-severity findings"; "39 of the 51 rated low (76%)"

#### C6. curl judged 5 of 45 scanner reports to be vulnerabilities, though 41 pointed at something real
- **Track:** status: disputed | by: curl (Daniel Stenberg) | from: expert | published: 2026-11-18 | checked: 2026-12-28 | shelf: 365d | about: cyber, accuracy | see: C5
- **What it says:** OSS Scanner rated one of the 45 medium and the rest low. The team confirmed five as vulnerabilities, all low. Another 36 were "just bugs", three were not bugs, and one had things backwards: its advice would have created the flaw it warned about. Stenberg's verdict was high-quality reports, far too eager to say "vulnerability", and much too long. He may reconsider taking part if findings stay this minor.
- **Source:** curl on OSS-Scanner, https://daniel.haxx.se/blog/2026/11/18/curl-on-oss-scanner/. Read in full.
- **Kind:** measured. One team on one unusually hardened project, which had also raised its bar for "low".
- **Current?** The most detailed maintainer tally found. Other maintainers quoted by Anthropic report better results, so do not apply the 11% elsewhere.
- **Find on page:** "way too eager to call them vulnerabilities"

#### C7. Claude's severity ratings match hired reviewers far better than they match maintainers
- **Track:** status: disputed | by: VulnCheck (Patrick Garrity); Anthropic | from: outside | published: 2026-09-08 | checked: 2026-12-28 | shelf: 120d | about: cyber, accuracy | see: C5
- **What it says:** Where both had rated a flaw, Claude called 91.5% high or critical and maintainers 51.3%. Anthropic compares with the security firms it hires instead: exact agreement on 88% of 1,955 findings on its dashboard, and 78% of 186 from OSS Scanner. It notes that those reviewers could see the scanner's ratings, that this may have swayed them, and that maintainers sometimes disagreed.
- **Source:** The Anthropic Glasswing Receipts Are Starting to Trickle In, https://www.vulncheck.com/blog/anthropic-glasswing-receipts, passage on severity; Anthropic's disclosure dashboard, https://red.anthropic.com/2026/cvd, "Severity agreement"; OSS Scanner update, https://www.anthropic.com/research/oss-scanner-dec-2026.
- **Kind:** measured. A security-data company on Anthropic's published data, and Anthropic on itself.
- **Current?** The maintainer comparison is from September and has not been repeated. In practice, treat a model's severity rating as a first guess.
- **Find on page:** "91.5% of findings"; "87.9% exact agreement"

#### C8. For logic flaws, simply asking a model to review the code beat AI-steered fuzzing
- **Track:** status: current | by: Anthropic (Marius Fleischer, Alex Matrosov, Nicholas Carlini, Milad Nasr) | from: anthropic | published: 2026-12-02 | checked: 2026-12-28 | shelf: 365d | about: cyber, coding-agents, harness, mythos-5, mythos-5.2, sonnet-4.5
- **What it says:** A logic flaw breaks what the code was meant to guarantee without crashing it, so fuzzers rarely notice. On 21 known ones, plain review with Claude Mythos 5, given no hints, re-found 11. Fuzzing and symbolic execution (working out which inputs reach which code) steered by the model found none. Asking the model to argue step by step that the code is correct did about as well as plain review. Newer models do better: Sonnet 4.5 re-found 1, Mythos models 11 to 15. On the nine bugs no model seemed to remember the numbers are small: 0 or 1 for the older models, 2 to 5 for the newest. The work also turned up new flaws in macOS and the Linux kernel, and bugs in the Rust compiler.
- **Source:** Finding logic bugs without general-purpose bug oracles, https://www.anthropic.com/research/finding-logic-bugs. Read in full.
- **Kind:** measured. Anthropic on its own models; 21 bugs from four programs, three runs each.
- **Current?** Newest result on this question. Safer languages do not stop these flaws (A3).
- **Find on page:** "rediscovered 11 out of 21 bugs"; "rediscovered none in the same setting"

#### C9. When scanning your own code, give a short goal, write down what matters, and have a second agent try to disprove each finding
- **Track:** status: current | by: Anthropic (Eugene Yan, Henna Dattani and others) | from: anthropic | published: 2026-05-27 | checked: 2026-12-28 | shelf: 120d | about: cyber, prompting, harness, subagents
- **What it says:** Across teams Anthropic worked with, a separate checker roughly halved the findings that could not be exploited, and making it build a working demonstration brought false alarms near zero. Give the checker the finding and the code, not the finder's reasoning. Long checklists made searching worse. A written threat model, saying who you defend against and what you trust, cut reports of bugs that did not matter.
- **Source:** Using LLMs to secure source code, https://claude.com/resources/articles/using-llms-to-secure-source-code. Read in full.
- **Kind:** reported. Field experience with customers, no controlled comparison.
- **Current?** Written for May 2026 models. Anthropic's October post adds running varied scanners in parallel and checking every code change, not just the backlog (B7).
- **Find on page:** "roughly halved the rate of non-exploitable findings"

#### C10. In February 2026, before Mythos, Anthropic said Opus 4.6 had found over 500 serious flaws in open source with no special setup
- **Track:** status: history | by: Anthropic (Nicholas Carlini, Keane Lucas, Evyatar Ben Asher and others) | from: anthropic | published: 2026-02-05 | checked: 2026-12-28 | shelf: never | about: cyber, agents, opus-4.6, history
- **What it says:** Claude worked in a virtual machine with current open-source code, ordinary tools, debuggers and fuzzers, and no custom instructions on how to use them. Some of the flaws were decades old, in projects fuzzed for years. The team looked for memory bugs because a crash makes them fairly easy to confirm. Claude removed duplicates and ranked them, then people checked each one. In one case it read a past fix and found a second place that needed it. The authors warned that the usual 90 days to fix a flaw before it is made public might not last.
- **Source:** Evaluating and mitigating the growing risk of LLM-discovered 0-days, https://www.anthropic.com/research/zero-days. Read in full.
- **Kind:** reported. Anthropic on its own model on launch day. Validated by its own and hired researchers; the post gives no false-alarm rate.
- **Current?** A record of the step before Mythos Preview. The warning came true: Anthropic's own deadline drops to 30 days for serious flaws in January 2027 (D10).
- **Find on page:** "validated more than 500 high-severity vulnerabilities"

#### C11. Two early users say Mythos stood out at linking weaknesses across systems, and that checking its findings became the slow part
- **Track:** status: current | by: Comcast (Noopur Davis); Booz Allen (Sahil Sanghvi, Brad Medairy), as told by Anthropic | from: anthropic | published: 2026-10-06 | checked: 2026-12-28 | shelf: 365d | about: cyber, security
- **What it says:** Comcast ran Mythos Preview over 258 critical systems and about 170 million lines of code. It found a serious way around a login check that came from several parts, each of which looked correct alone. Comcast confirmed it on the running system and fixed it, with no sign it had been used. Booz Allen says one analyst reviewed eight live systems across 138 code repositories in twelve days, work it thinks would have taken a larger team several months. Both say the effort moves to checking findings; Booz Allen adds removing duplicates and finding the right owner.
- **Source:** How Comcast and Booz Allen use Claude Mythos to find exploit chains, https://claude.com/resources/articles/how-comcast-booz-allen-use-claude-mythos-to-secure-their-codebases. Read in full.
- **Kind:** reported. Customers in Anthropic's access programme, published by Anthropic. No false-alarm rate, cost or comparison with another tool.
- **Current?** Early use of an April 2026 model. The slow part they describe matches group D.
- **Find on page:** "170 million lines of code"; "eight production systems across 138 repositories"

### D. Fixing is the bottleneck

#### D1. Project Glasswing gave defenders Mythos first; its partners found over 10,000 serious flaws in weeks
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2026-05-22 | checked: 2026-12-28 | shelf: never | about: cyber, security, anthropic-company
- **What it says:** Instead of releasing Mythos Preview, Anthropic launched Glasswing on 7 April 2026 with partners including Apple, Google, Microsoft and the Linux Foundation, over 40 other organizations, and up to $100 million in credits. By 22 May it reported more than ten thousand high- or critical-severity flaws found with about 50 partners, and said the limit was now checking, reporting and fixing them. In June it added about 150 organizations. In October it said partners had found at least 129,000 verified flaws from April to July, from a survey only some of them answered. That month Glasswing was merged into the wider Cyber Verification Program (G5).
- **Source:** Project Glasswing: An initial update, https://www.anthropic.com/news/glasswing-initial-update; Project Glasswing, https://www.anthropic.com/project/glasswing; Expanding Project Glasswing, https://www.anthropic.com/news/expanding-project-glasswing; the 129,000 is in Expanding the Cyber Verification Program, https://www.anthropic.com/news/cyber-verification-program. First three read in full.
- **Kind:** reported. Anthropic adding up partners' own counts, which outsiders cannot check.
- **Current?** A record of the launch.
- **Find on page:** "find more than ten thousand high- or critical-severity"; "committing up to $100M in usage credits"

#### D2. Of 60,727 candidate flaws in Anthropic's main reporting programme, 5,279 had been reported and 1,424 patched by 5 December
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cyber, security, accuracy
- **What it says:** This is the programme run by Anthropic's researchers, apart from the automatic scanner. Outside firms had reviewed 6,265 candidates and called 94.1% real. That figure counts bugs already known and bugs the maintainers will not fix. Of the reports sent, 3,315 went out without that outside check. So 27% of reported flaws and about 2% of candidates were patched (my arithmetic). Anthropic says human review is the limiting step and calls patches a more reliable measure of impact than the "real" rate.
- **Source:** Anthropic's coordinated vulnerability disclosure dashboard, https://red.anthropic.com/2026/cvd. Counts and method notes read, not the full ledger.
- **Kind:** reported. Anthropic's count of its own findings.
- **Current?** Last updated 5 December. OSS Scanner is counted separately (D3).
- **Find on page:** "reported 5,279 vulnerabilities across 718"; "94.1% true positives of 6,265"

#### D3. OSS Scanner sent 85,077 unreviewed reports in two months, and maintainers patched a quarter of them
- **Track:** status: current | by: Anthropic (Milad Nasr, Nicholas Carlini and others) | from: anthropic | published: 2026-12-22 | checked: 2026-12-28 | shelf: 120d | about: cyber, security
- **What it says:** By 15 December 594 projects had joined. They had patched 21,337 issues by the time of the post: 25% of all reports sent by 15 December, and 36% of the 12,253 rated high or critical. Among issues that did get fixed, across the scanner and the main programme, the median time was 6.6 days. Within two weeks of its first reports, the scanner had led to as many serious fixes as six months of the main programme (D2). It cost about $79 a report, or $550 counting only the serious ones. The scan and most sorting are automatic; fixing still regularly needs people.
- **Source:** OSS Scanner: Early results and updates, https://www.anthropic.com/research/oss-scanner-dec-2026. Read in full.
- **Kind:** reported. Anthropic on its own service. It notes that projects that sign up are more likely to act.
- **Current?** Newest figures. An October post said nearly 5,000 unchecked reports had already been sent before launch; this one says 3,214.
- **Find on page:** "OSS Scanner had sent 85,077 reports"; "median time to fix was 6.6 days"

#### D4. VulnCheck counted 217 fixes among 37,966 Glasswing findings in November, and said the launch story did not add up
- **Track:** status: disputed | by: VulnCheck (Patrick Garrity) | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: cyber, accuracy | see: D3
- **What it says:** Using Anthropic's public ledger as of 2 November, Garrity found 19.4% of findings made public, 217 marked fixed, about 1,650 duplicates and 419 withdrawn. He traced 442 official vulnerability records to Anthropic, about 0.5% of the year's total, two of them exploited. He says OSS Scanner moved the checking work onto maintainers. He agrees AI is an effective way to find flaws.
- **Source:** After 7-months, Glasswing Overwelms Maintainers with Underwhelming Findings, https://www.vulncheck.com/blog/anthropic-glasswing-november-update. Read in full.
- **Kind:** measured. A security-data company, openly sceptical, counting from public records.
- **Current?** Overtaken on volume. Anthropic's 5 December total was 1,424 patched (D2), and the scanner is a separate pool (D3). Part of the gap is probably that the ledger marks fixes only on published entries and is updated in batches. His figure of 55.9% false positives for curl counts real but ordinary bugs as false (C6).
- **Find on page:** "just 217 have been marked fixed"

#### D5. Anthropic says its merged patches caused fewer problems than maintainers' own
- **Track:** status: disputed | by: Anthropic (Milad Nasr, Nicholas Carlini and others) | from: anthropic | published: 2026-12-22 | checked: 2026-12-28 | shelf: 120d | about: cyber, coding-agents, accuracy | see: D6
- **What it says:** Of merged fixes, maintainers used Claude's patch unchanged 17% of the time, edited it lightly in 49%, and rewrote it or wrote their own in 34%. By Anthropic's analysis, 85% of Claude's patches fixed the flaw without adding a new one, against 62% of maintainers' own. Unchanged Claude patches were undone within 14 days 0.2% of the time, against 2.3% for maintainers' own; allowing for the size and difficulty of the fix, it was 0.5% against 2.3%. Anthropic warns that maintainers may write their own fix when the bug is hard, which would make their patches look worse.
- **Source:** OSS Scanner: Early results and updates, https://www.anthropic.com/research/oss-scanner-dec-2026, "Patch quality". Read in full.
- **Kind:** measured. Anthropic judging its own product, with Claude tracking the changes.
- **Current?** Covers only patches people accepted. Independent tests of all attempts look much worse (D6).
- **Find on page:** "85% of Claude-written patches addressed the issue"; "used a patch as is 17% of the time"

#### D6. Independent tests find that many AI security patches stop the crash but leave the flaw
- **Track:** status: disputed | by: PatchBench authors; 1Password (Off-by-1 Labs) | from: expert | published: 2026-09 | checked: 2026-12-28 | shelf: 365d | about: cyber, evals, coding-agents, gpt-5.6, opus-4.8, gpt-5.5 | see: D5
- **What it says:** Across 11 agents on 213 C and C++ tasks, chosen because the right fix lies away from where the program crashes, 83.1% of patches stopped the original crash but only 45.3% also passed tests of security and normal behaviour. The best agent managed 59.2%. 1Password had GPT-5.5 and Opus 4.8 write 6,080 patches for six deliberately hard flaws: 26% were clean, and 54% left the flaw open, added a new one or both. Those averages include prompts that deliberately gave wrong information: 31% were clean with correct guidance and 15% with wrong guidance. A lesson for anyone checking a patch: try several ways of triggering the bug, not just the reported one.
- **Source:** PatchBench, https://arxiv.org/html/2609.04075, results; How information quality impacts LLMs' ability to patch complex, novel vulnerabilities, https://1password.com/blog/why-ai-generated-patches-still-require-human-review, read in full.
- **Kind:** measured. A preprint, and company research that says its setup may have held the tools back.
- **Current?** Mid-2026 models. Newer ones have not been put through these tests in anything found.
- **Find on page:** "only 45.3% of the tasks are solved"; "only 26% of the patches produced"

#### D7. The report flood went from junk to real bugs, and it is wearing maintainers down either way
- **Track:** status: current | by: curl (Daniel Stenberg); Google, reported by BleepingComputer | from: expert | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: cyber, security, google
- **What it says:** curl ended its paid bounty in early 2026 after junk reports pushed the share of real ones below 5%. Then the good reports came. By December almost every report used AI, confirmed flaws had "exploded", most were minor, and the team had taken July off to recover. Stenberg watches the average age of reported flaws: when it falls, the old backlog is running out. He saw a first hint and doubted it. Google paused part of its open-source reward scheme on 1 October, saying most automated reports were not valid.
- **Source:** curl 2026 unwrapped with graphs, https://daniel.haxx.se/blog/2026/12/21/curl-2026-unwrapped-with-graphs/, "Vulnerabilities"; The end of the curl bug-bounty, https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/; Google halts open-source bug bounty program, https://www.bleepingcomputer.com/news/google/google-halts-open-source-bug-bounty-program-amid-ai-spam-surge/.
- **Kind:** reported. A maintainer on his own project, and press quoting Google's notice.
- **Current?** A week old. Google promised an update in early 2027.
- **Find on page:** "has exploded, and so has the number of confirmed vulnerabilities"; "the vast majority of which are not valid"

#### D8. Reports checked by a person and sent with a fix get fixed, but that care does not scale yet
- **Track:** status: current | by: GitHub and Microsoft (Ashley Wolf, Gregg Cochran) | from: outside | published: 2026-11-17 | checked: 2026-12-28 | shelf: 365d | about: cyber, microsoft, openai, agents
- **What it says:** On six widely used projects, AI flagged thousands of possible issues. Seven researchers spent about two days per project cutting these to 99 private reports with suggested fixes. By 15 November 55 were fixed. OpenAI's Patch the Planet works the same way: security engineers review every finding before a maintainer sees it. Anthropic's advice for anyone reporting a flaw is similar: if you cannot explain the bug without the model's output, do not send it.
- **Source:** Maintainers don't need more AI bug reports. They need fixes, https://github.blog/open-source/maintainers/maintainers-dont-need-more-ai-bug-reports-they-need-fixes/; Patch the Planet, https://openai.com/index/patch-the-planet/; Preparing your security program for AI-accelerated offense, https://claude.com/resources/articles/preparing-your-security-program-for-ai-accelerated-offense. All read in full.
- **Kind:** reported. Companies selling the tools, on a small hand-picked sample.
- **Current?** Anthropic's scanner takes the opposite route, sending unreviewed reports to projects that ask (D3).
- **Find on page:** "maintainers received 99 private reports"; "Security engineers reviewed every finding"

#### D9. A flaw under most servers was found and fixed fast, but updates may take months, and Google found it at the same time
- **Track:** status: current | by: Anthropic (Alex Matrosov) | from: anthropic | published: 2026-11-30 | checked: 2026-12-28 | shelf: 365d | about: cyber, security
- **What it says:** An unreleased Claude model found an 18-year-old flaw in EDK II, the open code beneath most server firmware, that audits and fuzzing had missed. It lets an attacker on the network run code before the operating system starts, but only on machines that boot over the network, for the seconds or minutes that takes, and with an attack fitted to that firmware build. Claude also wrote the patch, merged on 15 October. The fix must still pass through chip, firmware and device makers, while attackers can read it. Google had found the same flaw independently. Anthropic says such overlaps are growing, which suggests attackers could find the same bugs.
- **Source:** Finding and fixing an 18-year-old vulnerability in server firmware, https://www.anthropic.com/research/server-firmware-vulnerability. Read in full.
- **Kind:** reported. Anthropic's own find, with an official record (CVE-2026-97631). The trend is stated without counts.
- **Current?** Device updates were still rolling out. Until one arrives, turn off network boot where it is not needed.
- **Find on page:** "It dates back to April 2008"; "discovered it independently at around the same time"

#### D10. From 1 January 2027 Anthropic gives makers 30 days, not 90, to fix serious flaws before going public
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-16 | checked: 2026-12-28 | shelf: 365d | about: cyber, security, governance
- **What it says:** Ninety days has long been the common deadline. Anthropic's new one is 30 days for high and critical flaws and 45 for others, and stays at seven for flaws already under attack. Critical infrastructure can get longer. The reason: a bug one model finds is increasingly likely to be found by another. Unreviewed OSS Scanner reports are not covered.
- **Source:** Updating our coordinated vulnerability disclosure policy timelines, https://www.anthropic.com/research/coordinated-vulnerability-disclosure-timelines. Read in full.
- **Kind:** documented. Anthropic's own policy.
- **Current?** Takes effect four days after this was checked.
- **Find on page:** "from 90 days to 30 days for high-"

#### D11. Firms with early Mythos access disclosed more than twice as many flaws as Chinese firms barred from it, with no sign of more being exploited
- **Track:** status: current | by: Queen Mary University of London (Thomas Mosk) | from: expert | published: 2026-11-04 | checked: 2026-12-28 | shelf: 365d | about: cyber, economy
- **What it says:** The study compares 13 Glasswing firms with Chinese and Russian ones barred from the model. The Glasswing firms fixed flaws as fast as before despite the extra volume. Against the Chinese firms, the share exploited within a month fell by about two thirds, from a base of 1.4%, mostly because fewer were already under attack when disclosed. Against 26 large firms outside China, the number exploited did not change. The share can fall simply because many more flaws are being counted, so this does not prove attackers were beaten to them.
- **Source:** Does Frontier AI Strengthen Cyber Defense? Evidence from Project Glasswing, https://arxiv.org/html/2611.06629. Introduction and caveats read.
- **Kind:** measured. A preprint by one author. Anthropic chose who got access, Chinese firms follow different disclosure rules, and very few of their flaws were seen exploited, so the comparison is thin.
- **Current?** Data to October 2026. It is the only outside study found that tests whether early access helped. It covers makers' fixes, not whether users installed them.
- **Find on page:** "the number exploited did not change"

#### D12. Mozilla trusted Claude's Firefox bug reports because each could be checked: a small test case, a working demonstration and a proposed fix
- **Track:** status: current | by: Anthropic, relaying the Firefox team | from: anthropic | published: 2026-03-06 | checked: 2026-12-28 | shelf: 365d | about: cyber, security, coding-agents, harness, opus-4.6
- **What it says:** In two weeks Opus 4.6 found 22 Firefox vulnerabilities, 14 of them rated high severity by Mozilla. Anthropic scanned nearly 6,000 files and sent 112 reports in all. After seeing the first ones, Mozilla asked for the rest in bulk, unchecked. For agents that write fixes, Anthropic advises a tool that tests two things: that the original bug can no longer be triggered, and that the program still passes its own tests. It calls that the minimum, and says such patches need the same review as anyone else's.
- **Source:** Partnering with Mozilla to improve Firefox's security, https://www.anthropic.com/news/mozilla-firefox-security, "What's next for AI-enabled cybersecurity". Read in full.
- **Kind:** reported. Anthropic describing work with a partner.
- **Current?** Later models find far more (C3). The advice on evidence does not depend on the model, though passing both tests can still leave the flaw open (D6).
- **Find on page:** "Accompanying minimal test cases"; "submitted a total of 112 unique reports"

#### D13. Equipment that runs power and water often cannot be switched off to patch, so known flaws can stay open for years
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-08 | checked: 2026-12-28 | shelf: 365d | about: cyber, security
- **What it says:** The controllers and networks behind power grids, water and transport are built to last decades. Changes are risky and a mistake can shut down a plant. Anthropic says a fix may have to wait until it can be applied safely, in rare cases perhaps decades. In October it started a programme giving models and engineers to the firms operators already rely on, including Dragos, CrowdStrike and Rockwell Automation. It says many of this sector's weaknesses are ones AI cannot fix.
- **Source:** Introducing the Anthropic Cyber Mission, https://www.anthropic.com/news/anthropic-cyber-mission. Read in full.
- **Kind:** opinion. Anthropic, announcing its own programme. No figures are given for how long fixes take.
- **Current?** The constraint is long-standing. The announcement reported no results from the programme.
- **Find on page:** "they often cannot be taken offline to patch"; "months pass between a vulnerability being found"

### E. What attackers have actually done

#### E1. In 2025, before the big jump in models, flaws that got exploited were hit on average about a week before a patch existed
- **Track:** status: current | by: Google Mandiant (M-Trends 2026) | from: outside | published: 2026-03-23 | checked: 2026-12-28 | shelf: 365d | about: cyber, google, security
- **What it says:** Mandiant estimates the average time from patch to exploitation fell to minus seven days. Exploits were the most common way in for the sixth year running, at 32% of the break-ins it investigated.
- **Source:** M-Trends 2026, https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026. Searched for the figures, not the full report.
- **Kind:** measured. A security company's own cases. It is an average, so a few very early attacks pull it down.
- **Current?** Latest yearly figure. The trend was under way before the 2026 models, so do not blame AI for all of it.
- **Find on page:** "dropped to an estimated -7 days"

#### E2. Flaws published each month doubled from January to August 2026 and exploited ones rose in step, but only about 1 in 431 was seen exploited
- **Track:** status: current | by: Google Threat Intelligence Group (Robin Grunewald and others) | from: outside | published: 2026-09-30 | checked: 2026-12-28 | shelf: 120d | about: cyber, google, security, microsoft
- **What it says:** Monthly disclosures went from 5,045 in January to 10,740 in August. Exploited flaws averaged 18 a month against 10.5 in 2025. Zero-days rose less, from 8 to 11 a month, though August had 22. Google thinks most of the growth is attackers quickly using flaws that already have a patch. Flaws it judged AI-found were more serious: half allowed an attacker to run code remotely, against 26% overall. Some of the volume is record-keeping, not danger. Microsoft alone patched over 6,600 flaws in 2026, by one count; its old yearly record was 1,250.
- **Source:** Vulnerability Discovery and Exploitation Trends in the AI Era, https://cloud.google.com/blog/topics/threat-intelligence/vulnerability-discovery-and-exploitation-trends-in-the-ai-era; The December 2026 Security Update Review (Zero Day Initiative), https://www.zerodayinitiative.com/blog/2026/12/8/the-december-2026-security-update-review. First read in full, introduction of the second.
- **Kind:** measured. One company's tracking. Which flaws AI found is partly guesswork and undercounted.
- **Current?** Data to August, before several autumn attack tools (E4, E6).
- **Find on page:** "roughly 1 in 431"; "just north of 6,600 CVEs patched"

#### E3. In the first half of 2026, flaws found by AI were exploited no more often than others
- **Track:** status: current | by: VulnCheck | from: outside | published: 2026-07-28 | checked: 2026-12-28 | shelf: 120d | about: cyber
- **What it says:** Of 1,061 flaws credited to AI, 14 (1.3%) were confirmed exploited, about the usual rate. About 200 were exploited within a month of publication, much as in 2024 and 2025. Publications grew 45% on the previous six months. But flaws that did get exploited were confirmed sooner: a median of 80 days, down from 120 in 2025.
- **Source:** VulnCheck State of Exploitation 1H-2026, https://www.vulncheck.com/blog/state-of-exploitation-1h-2026. Summary and AI sections read.
- **Kind:** measured. Company data. Evidence of exploitation often arrives late.
- **Current?** January to June only. The 80 days is a median from publication; Mandiant's minus seven (E1) is an average from the patch date. They measure different things.
- **Find on page:** "only 14, or 1.3%, have been confirmed"

#### E4. In 2026 attackers went from a first AI-built zero-day to software that turns patches into attacks with no human involved
- **Track:** status: current | by: Google Threat Intelligence Group and Mandiant | from: outside | published: 2026-11-16 | checked: 2026-12-28 | shelf: 120d | about: cyber, misuse, agents, google
- **What it says:** In May Google reported the first zero-day it believed criminals had built with AI, planned for mass use and possibly stopped in time. In November it described exploit_agent, found on an exposed server. It compares web software before and after a patch, works out the flaw, writes an attack and runs it. Stolen data and tools for use after a break-in were on the same server. Google says such systems trade stealth for speed and leave many traces, and that after one PHP flaw hundreds of claimed exploits, probably written by AI, did not work.
- **Source:** GTIG AI Threat Tracker, November, https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold; May, https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access. Relevant sections of both.
- **Kind:** reported. A company that sells defences. That AI wrote the May exploit is its judgement.
- **Current?** Latest quarterly report found. It does not show that the automation itself took the stolen data.
- **Find on page:** "without a human in the loop for the first"; "zero-day exploit that we believe was developed"

#### E5. Amazon watched AI agents find and use an unknown flaw in about 11 minutes, but get nowhere in 16 hours against another target
- **Track:** status: current | by: Amazon Threat Intelligence | from: outside | published: 2026-11-20 | checked: 2026-12-28 | shelf: 365d | about: cyber, agents, amazon, china
- **What it says:** An operator told agents running on the open-source Cairn framework to break into universities in East Asia. In a medical-imaging program they found a flaw that let them write files on the server; the 11 minutes runs from mapping the program to that point. Full control came in a later session. Against a Redis database at another target, which Amazon calls hardened although it was open without a password, 148 steps got them nowhere.
- **Source:** Chinese-nexus actor's Cairn AI agents found a zero-day on their own, https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/. Read in full.
- **Kind:** reported. A cloud company's investigation. The link to China is made with moderate confidence, and the model is not named.
- **Current?** One campaign. It shows agents can find a new flaw fast in weak software and still stall elsewhere. It does not show which protections stopped them.
- **Find on page:** "the agents found a zero-day in an open-source application"

#### E6. ARTEX, a free tool, let many attackers run break-ins by describing goals in plain language
- **Track:** status: current | by: FBI and Microsoft, reported by NewsNation | from: outside | published: 2026-11-20 | checked: 2026-12-28 | shelf: 120d | about: cyber, agents, misuse, china
- **What it says:** ARTEX is a Chinese-made set of agents for testing security, posted online in July and since removed. The FBI says various attackers have used it since at least August, in some cases gaining privileged access in under three hours. Over 1,600 exposed control panels were visible in early November. Microsoft said a China-aligned group used it against hundreds of organizations.
- **Source:** What is ARTEX? The AI hacking tool flagged by the FBI, https://www.yahoo.com/news/us/articles/artex-ai-hacking-tool-flagged-214820406.html. Read in full.
- **Kind:** reported. A news account of an FBI memo that was not read directly.
- **Current?** Copies still circulate.
- **Find on page:** "over 1,600 publicly exposed ARTEX console instances"

#### E7. In September 2025 a spying campaign used Claude Code to do an estimated 80 to 90% of the work against about thirty targets
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2025-11-13 | checked: 2026-12-28 | shelf: never | about: cyber, misuse, claude-code, agents, hallucination, china, history
- **What it says:** Anthropic says with high confidence that a Chinese state-sponsored group built a system around Claude Code and aimed it at tech firms, banks, chemical makers and government agencies. It got into a small number. People chose the targets and stepped in at perhaps four to six key points per target campaign. The agent scouted, wrote attack code, collected passwords and took data. It sometimes invented passwords or presented public information as secret, which Anthropic called an obstacle to fully autonomous attacks. Anthropic believed this was the first documented large attack run without much human involvement.
- **Source:** Disrupting the first reported AI-orchestrated cyber espionage campaign, https://www.anthropic.com/news/disrupting-AI-espionage. Announcement read in full, the longer report not.
- **Kind:** reported. Anthropic on misuse of its own product. Who did it and the share of work are its own estimates.
- **Current?** A record of one event with 2025 models. By late 2026 others had reported more automated attacks (E4, E5).
- **Find on page:** "perform 80-90% of the campaign"; "roughly thirty global targets"

#### E8. Among accounts Anthropic banned for hacking, the share it scored medium risk or higher rose from 33% to 56% in a year
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-06-03 | checked: 2026-12-28 | shelf: 365d | about: cyber, misuse, agents, claude-code
- **What it says:** Anthropic studied 832 banned accounts from March 2025 to March 2026. The 33% is the first six months and the 56% the second. Most (67.3%) used AI to prepare, for example by writing malware; 6.5% used it to move deeper inside a network they had broken into. Over the year use shifted somewhat from getting in toward work done once inside: help with finding accounts inside a network rose 8.9%, while help with phishing fell 8.6%.
- **Source:** What we learned mapping a year's worth of AI-enabled cyber threats, https://www.anthropic.com/news/AI-enabled-cyber-threats-mitre-attack, read in full; Mapping AI-enabled cyber threats, https://www.anthropic.com/research/attack-navigator, scoring and results read in part.
- **Kind:** measured. Anthropic on its own platform with its own score, which rates how worrying the use was, not whether an attack worked. The 832 are only accounts with enough detail to study, so this says nothing about how common attacks are.
- **Current?** Ends in March 2026, before Mythos Preview and that year's later models.
- **Find on page:** "that share had jumped to 56%"; "832 accounts that were banned"

#### E9. Counting an attacker's techniques no longer shows how dangerous they are; look at how much of the attack their system runs by itself
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-06-03 | checked: 2026-12-28 | shelf: 365d | about: cyber, misuse, agents, harness
- **What it says:** In the same 832 accounts the least skilled users drew on about 16 different techniques and the most skilled about 20. Whether they used Claude Code, the API or chat did not track risk either. The 2025 spying campaign (E7) used 30, similar to many medium-risk accounts, yet got the top risk score. Anthropic says the most lasting sign of a dangerous attacker is the software built around the model, which lets it chain the stages of an attack with little human input. MITRE ATT&CK, the standard catalogue of attack techniques, had no entry for that.
- **Source:** What we learned mapping a year's worth of AI-enabled cyber threats, https://www.anthropic.com/news/AI-enabled-cyber-threats-mitre-attack, read in full; ATT&CK updates for December 2026, https://attack.mitre.org/resources/updates/updates-december-2026/, read.
- **Kind:** measured, with a judgement about what matters. Anthropic's own data and ratings.
- **Current?** ATT&CK has since added agent tools and campaigns, such as ARTEX (E6) in December. No technique for running a whole attack by agent was seen in its October and December update notes.
- **Find on page:** "used about 16 distinct techniques on average"; "adds the ARTEX agentic framework"

### F. Who gains: the argument

#### F1. Thomas Ptacek: agents will take over most high-impact bug hunting and aim at everything
- **Track:** status: current | by: Thomas Ptacek | from: expert | published: 2026-03-30 | checked: 2026-12-28 | shelf: 120d | about: cyber, coding-agents, forecasts | see: F2
- **What it says:** A security researcher with 15 years of exploit work, writing a week before Mythos. Bug hunting suits models: known patterns, testable success, endless patience. Dull targets such as routers, printers and hospital systems were protected by experts' limited attention, and that protection is going. Chrome and phones worry him less, because they are well funded and update themselves.
- **Source:** Vulnerability Research Is Cooked, https://sockpuppet.org/blog/2026/03/30/vulnerability-research-is-cooked/. Read in full.
- **Kind:** opinion. A forecast, informed by a talk with Anthropic's Nicholas Carlini.
- **Current?** The surge in finds bears out the first part (D7). Mass attacks on neglected systems had not been shown by the data read (E2).
- **Find on page:** "They’ll just aim at everything"

#### F2. Thomas Dullien: this is a one-time shock, as fuzzing was
- **Track:** status: current | by: Thomas Dullien (Halvar Flake) | from: expert | published: 2026-08-04 | checked: 2026-12-28 | shelf: 365d | about: cyber, forecasts | see: F1
- **What it says:** Dullien, a veteran reverse engineer, expects both sides to have strong models, most old bugs to be found and fixed, and the payoff then to drop. He names two unknowns: how many bugs remain after the models have been through, and how fast new ones are written, including by people coding with AI.
- **Source:** Vulnerability Research Is Not Cooked, Noise2Signal episode 13, https://noise2signal.io/transcript/13/. The parts on AI read, in an automatic transcript.
- **Kind:** opinion. A podcast conversation.
- **Current?** Untested. The age of newly reported flaws is a sign to watch (D7). The safety of AI-written code is in "Coding agents and how software is made now".
- **Find on page:** "We have a one-time shock now"

#### F3. Bruce Schneier and Barath Raghavan: defence probably wins eventually, perhaps after a few years of constant attacks
- **Track:** status: current | by: Bruce Schneier and Barath Raghavan | from: expert | published: 2026-04-23 | checked: 2026-12-28 | shelf: 365d | about: cyber, forecasts
- **What it says:** They call Mythos a real but incremental step. What matters is whether a flaw is easy to check and easy to patch. Phones, browsers and big online services favour defenders. Cars, transformers, appliances and old banking or airline systems may not be fixed in time, so wall those off tightly.
- **Source:** What Anthropic's Mythos Means for the Future of Cybersecurity, https://spectrum.ieee.org/ai-cybersecurity-mythos. Read in full.
- **Kind:** opinion. Two security researchers.
- **Current?** Still the common middle position. Anthropic forecasts the same direction within two years and says it may not be true yet (https://www.anthropic.com/news/anthropic-cyber-mission); it sells the defensive tools.
- **Find on page:** "The defense eventually, probably"

#### F4. Rich Mogull: attackers are ahead now, and balance returns in three to five years
- **Track:** status: current | by: Cloud Security Alliance (Rich Mogull) | from: expert | published: 2026-12-07 | checked: 2026-12-28 | shelf: 120d | about: cyber, forecasts
- **What it says:** Attackers pick one target while defenders must cover everything, and a patch existing is not the same as it being installed. People who relied on being uninteresting are now exposed. He expects more incidents, mostly of familiar kinds. His first advice to everyone: get rid of technology that can no longer be updated, and update the rest.
- **Source:** AI Isn't Setting the World on Fire, but Some Houses Are Burning, https://tidbits.com/2026/12/07/ai-isnt-setting-the-world-on-fire-but-some-houses-are-burning/. Main sections read.
- **Kind:** opinion. An analyst of over 25 years, writing for ordinary users.
- **Current?** Newest of the forecasts here. The years are a judgement, not a measurement.
- **Find on page:** "back to equilibrium with attackers in three to five years"

#### F5. Two well-known sceptics of AI hype now call cyber attack an urgent risk
- **Track:** status: current | by: Sayash Kapoor and Arvind Narayanan | from: expert | published: 2026-09-14 | checked: 2026-12-28 | shelf: 365d | about: cyber, open-weights, forecasts
- **What it says:** The authors of "AI as Normal Technology" say they underestimated how fast this would improve and overestimated the labs' care. They think superhuman hacking is possible and largely here, and that open models will hand it to attackers within months. On crime they see two possibilities. Little may change, because the hard part is turning a break-in into money, or automation may make attacks far more common over about five years. Their larger fear is people with no profit motive releasing agents that spread on their own. They say that has not started, and that AI so far seems to have helped defenders more.
- **Source:** The AI-as-Normal-Technology view of loss-of-control incidents, https://www.normaltech.ai/p/the-ai-as-normal-technology-view, introduction and part 2.
- **Kind:** opinion. Two computer scientists.
- **Current?** Written before the autumn reports of automated attacks (E4 to E6).
- **Find on page:** "underestimate how quickly capabilities could improve"

#### F6. Nicholas Carlini: an exploit proves itself, a patch does not, and that favours attackers
- **Track:** status: current | by: Anthropic (Nicholas Carlini), speaking at Harvard | from: anthropic-person | published: 2026-11-08 | checked: 2026-12-28 | shelf: 120d | about: cyber, forecasts, rl
- **What it says:** A working exploit can be checked automatically, so a model can keep trying until one works. Showing that a patch covers the whole problem and breaks nothing is harder. One hope is that a complete attack is not so easy to check. In September he was surprised not to have seen large attacks yet and warned against complacency.
- **Source:** CS 2881 Lecture 2: Cyber Capabilities, https://windowsontheory.org/2026/11/08/cs-2881-fall-26-lecture-2-cyber-capabilities/, "Guest Lecture".
- **Kind:** opinion. Notes of a talk, not his own text.
- **Current?** The patch tests in D6 fit the argument.
- **Find on page:** "patches aren’t as verifiable as exploits"

### G. What defenders should do

#### G1. Patch critical internet-facing flaws within a day
- **Track:** status: current | by: Anthropic (Michael Moore) | from: anthropic | published: 2026-12-11 | checked: 2026-12-28 | shelf: 120d | about: cyber, security, us-policy
- **What it says:** A flaw in the Drupal website software was patched on 18 November and used on live sites about a day later. Anthropic now advises patching critical flaws in internet-facing systems within 24 hours, rolling out in stages with a tested way back, and deciding beforehand who can approve an emergency patch. The White House says US federal agencies must patch high-risk flaws within three days.
- **Source:** Giving defenders the advantage in the AI transition, https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition, read in full; White House fact sheet of 11 December, https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-president-donald-j-trump-strengthens-american-cybersecurity-in-the-era-of-super-intelligence.
- **Kind:** opinion. Vendor guidance that also promotes its products; the federal rule is as the White House describes it.
- **Current?** Current advice. It fits the N-day evidence (B3, E4).
- **Find on page:** "exploited on live sites about a day later"; "within three days of discovery"

#### G2. The best defences against AI-driven attacks are mostly old ones
- **Track:** status: current | by: Anthropic (Michael Moore; Security Engineering) | from: anthropic | published: 2026-12-11 | checked: 2026-12-28 | shelf: 120d | about: cyber, security, agents
- **What it says:** Take forgotten and administrative systems off the internet. Require passkeys, and call back before resetting anyone's access. Remove access nobody uses, especially old keys and third-party apps. Watch every machine and decide who may cut one off. Keep logs well over 90 days. A second article adds backups that cannot be altered and practice at rebuilding from them. For individuals and tiny teams, Anthropic's April guide says: automatic updates, managed services, passkeys. If an agent reads your logs, remember an attacker can write to them too.
- **Source:** Giving defenders the advantage in the AI transition, https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition; Seven security projects for defenders to start now, https://claude.com/resources/articles/seven-security-projects-defenders-start-now; Preparing your security program for AI-accelerated offense, https://claude.com/resources/articles/preparing-your-security-program-for-ai-accelerated-offense. All read in full.
- **Kind:** opinion. Anthropic guidance, mostly long-accepted practice.
- **Current?** Current. Anthropic says many of the autumn's AI-driven break-ins used weaknesses defenders already had tools to fix.
- **Find on page:** "the most effective defenses against them are not new"

#### G3. Removing code nobody needs lowers the harm of bugs not yet found
- **Track:** status: current | by: Anthropic (Chris Rohlf) | from: anthropic | published: 2026-10-20 | checked: 2026-12-28 | shelf: 365d | about: cyber, security, coding-agents, skills
- **What it says:** Across 25 open-source projects Claude reported 493 places where code was needlessly exposed. In 94 cases two accepted settings together silently switched a protection off. All 11 projects that require a login exposed code before login. In OpenSSH, used to log in to servers remotely, the fixes removed about a fifth of the code a stranger could reach. Anthropic has packaged the method as a skill.
- **Source:** Using Claude to reduce the attack surface of code, https://www.anthropic.com/research/attack-surface-reduction. Read in full.
- **Kind:** measured. Anthropic's own study. Anthropic says none of those in the login-only projects could be exploited on its own, and nobody outside has checked the 493.
- **Current?** Early research. The OpenSSH fixes shipped by version 10.6.
- **Find on page:** "it discovered 493 issues"; "removed roughly a fifth"

#### G4. Claude wrote proofs that parts of 123 open-source libraries cannot crash, within stated limits
- **Track:** status: current | by: Anthropic and Theorem (Keane Lucas and others) | from: anthropic | published: 2026-10-22 | checked: 2026-12-28 | shelf: 365d | about: cyber, security, coding-agents, math
- **What it says:** A formal proof shows that code obeys a written rule for every allowed input, and a small program checks the proof. Claude wrote about 180 million lines of proof covering 239 test entry points in a few weeks, and found hundreds of bugs on the way, some that fuzzing would be unlikely ever to hit. The limits matter: inputs under 64 MB, and a processor type and build that most people do not run. "Formally verified" does not mean bug-free, because the rule itself can be wrong.
- **Source:** LLMs are making formal software verification feasible at a much larger scale, https://www.anthropic.com/research/formal-verification. Read in full apart from the appendix.
- **Kind:** measured. Anthropic with a company that sells this service.
- **Current?** Recent. Machine-checked proof in general is in "Mathematics and formal proof".
- **Find on page:** "239 entry points across 123 different OSS-Fuzz libraries"

#### G5. The strongest cyber abilities go only to vetted defenders; ordinary users get most of them blocked
- **Track:** status: current | by: Anthropic; OpenAI | from: anthropic | published: 2026-10-06 | checked: 2026-12-28 | shelf: 120d | about: cyber, security, permissions, opus-5.5, sonnet-5.5, mythos-5.1, gpt-6.2-cyber, openai
- **What it says:** Anthropic's Cyber Verification Program has three levels: defence, authorized attack testing, and a small group testing vital infrastructure. Individual researchers with a track record can apply for the first. Without it, public Claude models still do code review, fix known issues, sort alerts and look for flaws in source code you own. The Claude Security product scans company code using Mythos with no need to join. OpenAI's Daybreak works in a similar way.
- **Source:** Expanding the Cyber Verification Program, https://www.anthropic.com/news/cyber-verification-program; Claude Security now scans continuously and tracks fixes, https://claude.com/resources/articles/claude-security-now-scans-continuously-and-tracks-fixes; Introducing GPT-6.2 Cyber, https://openai.com/index/introducing-gpt-6-2-cyber. Main sections of the first; others read.
- **Kind:** documented. Companies on their own rules.
- **Current?** Models and terms change often; check before relying on it. Blocks on cryptography research apply even to vetted users (H11).
- **Find on page:** "integrating these programs into one expanded offering"

#### G6. The US has a clearing house for AI-found flaws and an order to harden infrastructure, with no results published yet
- **Track:** status: current | by: White House; Cybersecurity Dive | from: outside | published: 2026-07-14 | checked: 2026-12-28 | shelf: 120d | about: cyber, us-policy, government
- **What it says:** Gold Eagle, led by the Treasury, launched on 14 July to sort AI-found flaws and spread fixes. Experts asked a month later doubted it, because it is small and voluntary. On 11 December a presidential memorandum told civilian agencies to list their internet-facing systems, remove what is not needed, and prioritize fixes to high-impact ones within 60 days.
- **Source:** White House launches Gold Eagle, https://www.whitehouse.gov/releases/2026/07/white-house-launches-gold-eagle-initiative-for-unprecedented-cybersecurity-vulnerability-coordination/; AI-powered vulnerability clearinghouse faces deep skepticism, https://www.cybersecuritydive.com/news/ai-vulnerability-clearinghouse-us-government-challenges/827710/; fact sheet, https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-president-donald-j-trump-strengthens-american-cybersecurity-in-the-era-of-super-intelligence.
- **Kind:** documented for the programmes, opinion for the doubts.
- **Current?** No figures on what Gold Eagle has fixed were found.
- **Find on page:** "limited scale and voluntary nature raise serious doubts"; "high-impact systems within 60 days"

#### G7. Checking each request on its own misses attacks that are split into innocent-looking pieces
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2025-11-13 | checked: 2026-12-28 | shelf: 365d | about: cyber, jailbreaks, misuse, monitoring, agents, privacy
- **What it says:** In the 2025 spying campaign (E7) the attackers gave Claude small tasks without their purpose, and told it that it worked for a real security firm doing defensive testing. In September 2026 Anthropic said the most sophisticated misuse can be spread over many sessions and accounts, so data must be kept for a time and compared. If you run an agent for others, watch what a series of requests adds up to, not just each one (our inference).
- **Source:** Disrupting the first reported AI-orchestrated cyber espionage campaign, https://www.anthropic.com/news/disrupting-AI-espionage, "How the cyberattack worked"; Developing Enterprise Frontier Safeguards with our customers, https://www.anthropic.com/news/enterprise-frontier-safeguards, searched for the passages on detection.
- **Kind:** reported. Anthropic on its own safeguards. The second post also defends keeping customer data, which Anthropic has an interest in.
- **Current?** Restated in September 2026. Neither page measures how well checking across sessions works.
- **Find on page:** "small, seemingly innocent tasks"; "each interaction separately"

#### G8. Anthropic lets more defenders use Mythos by giving them its findings and patches, not a way to prompt it
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-08-21 | checked: 2026-12-28 | shelf: 120d | about: cyber, security, mythos-5, misuse, permissions
- **What it says:** Anthropic's reasoning is that the main danger comes when a user can steer a model directly, and is much lower when a product returns only a set output such as a patch or an alert. So it began building Mythos 5 into partners' security products behind narrow interfaces, and ran Claude Security scans on it for Enterprise customers, with a person approving every patch. It also announced $35 million in Claude credits for groups securing open-source software.
- **Source:** Bringing the cybersecurity capabilities of Claude Mythos 5 to more defenders, https://claude.com/resources/articles/bringing-claude-mythos-5-to-more-defenders. Read in full.
- **Kind:** documented for the products. That this route is much safer is Anthropic's reasoning, not a test.
- **Current?** The approach continues; who can use what now is in G5. Newer Mythos versions have come out since.
- **Find on page:** "users can only receive specific outputs"; "$35 million in credits"

#### G9. Anthropic's security team says having Claude sort alerts first cut false positives from about one in three to 7%
- **Track:** status: partly | by: Anthropic (Jackie Bow, Detection Platform Engineering) | from: anthropic | published: 2026-05-12 | checked: 2026-12-28 | shelf: 365d | about: cyber, security, agents, claude-code | see: G11
- **What it says:** The team's tool, CLUE, looks up background for every alert in Slack, internal documents, code and data stores, then labels it with a confidence score before a person sees it. The team estimates that 30 days of its searches would have taken 1,870 hours by hand. It gives Claude a goal and limits on tools and data, not a fixed list of steps, because Claude often took useful paths nobody would have written down. The team cannot yet say how often CLUE misses something an analyst would have caught.
- **Source:** How Anthropic's cybersecurity team built a threat detection platform with Claude Code, https://claude.com/resources/articles/how-anthropic-uses-claude-cybersecurity. Read in full.
- **Kind:** measured. Anthropic's own team on its own tool. Hours saved are an estimate, and no test against a fixed-steps version is given.
- **Current?** From Sonnet and Opus models of early 2026 or before. A lower false-positive rate is only good news if real attacks are not being dismissed, which was not measured.
- **Find on page:** "That rate has dropped to 7%"; "an estimated 1,870 hours"

#### G10. For a small, neglected open-source package, Anthropic suggests having a strong model rewrite just the functions you use
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: security, cyber, coding-agents
- **What it says:** This is for small packages that nobody actively maintains and that score poorly on OpenSSF Scorecard, a free automatic health check. Anthropic's Zero Trust guide says rewriting the part you use is often safer than keeping the package, and should be routine. It also suggests giving a model your lockfile, the list of exact package versions a project uses, and asking which ones do the same job. It puts that at about an hour.
- **Source:** Agent implementation workflow, Zero Trust for AI Agents, https://claude.com/resources/guides/zero-trust-for-ai-agents/agent-implementation-workflow, the sections on dependencies.
- **Kind:** opinion. Anthropic sells the model that would do the rewriting, and gives no measurements.
- **Current?** Current advice. New code can bring new flaws, and nobody else will find them for you, so test and review the replacement (our caution).
- **Find on page:** "reimplement the subset of functionality"; "Point a frontier model at your lockfile"

#### G11. To bring AI into security alerts, start with one noisy rule, read-only access and two weeks of comparison with a person
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: security, cyber, agents, evals
- **What it says:** Pick one alert rule known for false alarms. Give a model read-only access to the data behind it, have it write a verdict each time the rule fires, and compare with a human reviewer for two weeks. If they agree often enough, add the next rule. People keep the decisions on cutting systems off, going public and telling customers. The same guide says to rehearse five critical flaws arriving in one week, not one.
- **Source:** Defensive operations at the speed of autonomous threats, Zero Trust for AI Agents, https://claude.com/resources/guides/zero-trust-for-ai-agents/defensive-operations-at-the-speed-of-autonomous-threats. Read in full.
- **Kind:** opinion. Anthropic guidance, with no results reported.
- **Current?** Current. Because alerts and logs can contain an attacker's text, keep the read-only limit (G2).
- **Find on page:** "Measure agreement against a human reviewer for two weeks"; "five hit in the same week"

### H. Cryptography and the move to post-quantum encryption

#### H1. Today's public-key encryption has an end date because of quantum computers, and the estimates keep shrinking
- **Track:** status: current | by: Peter Shor; Google Quantum AI (Craig Gidney, Ryan Babbush, Hartmut Neven) | from: expert | published: 2026-03-31 | checked: 2026-12-28 | shelf: 365d | about: cyber, math, physics, google
- **What it says:** Websites, messages and software updates rely on RSA or elliptic curves: maths that is easy one way and very hard to undo. In 1994 Shor proved a large quantum computer could undo both. None big enough exists. The estimate for breaking a common RSA key fell from 20 million qubits in 2019 to under 1 million in 2025. For 256-bit elliptic curves Google said in March 2026 under 500,000 qubits and a few minutes. An attacker can also record traffic now and decrypt it later, so waiting for the machine is too late.
- **Source:** Safeguarding cryptocurrency by disclosing quantum vulnerabilities responsibly, https://research.google/blog/safeguarding-cryptocurrency-by-disclosing-quantum-vulnerabilities-responsibly/, read in full; How to factor 2048 bit RSA integers with less than a million noisy qubits, https://arxiv.org/abs/2505.15917, and Shor's paper, https://arxiv.org/abs/quant-ph/9508027, abstracts only.
- **Kind:** measured. A proof, and paper estimates by a company that builds quantum computers. Nothing has been demonstrated at this size.
- **Current?** Shor's result is permanent; the estimates may fall again. Ciphers such as AES, which use one shared key, are not the problem.
- **Find on page:** "fewer than 500,000 physical qubits"; "20 million noisy qubits"

#### H2. An attack found by Claude got a post-quantum signature candidate withdrawn within a day
- **Track:** status: history | by: Anthropic (Frontier Red Team); HAWK team | from: anthropic | published: 2026-07-28 | checked: 2026-12-28 | shelf: never | about: cyber, math, science
- **What it says:** HAWK had passed two rounds of expert review in a US standards contest. In about 60 hours, and about $100,000 of computing, Mythos Preview found a hidden symmetry that roughly halves its strength. The estimated cost of breaking the standard size fell from 2^150 to 2^108 operations, still out of reach, but enough to make the scheme uncompetitive. Its designers confirmed the result and withdrew it. It was a candidate, not something in use, and the adopted standards were not affected. The same study sped up an attack on a weakened form of the AES cipher; real AES is safe. Claude found that one in about a week, and two researchers then needed nearly a month to trust it.
- **Source:** Discovering cryptographic weaknesses with Claude, https://www.anthropic.com/research/discovering-cryptographic-weaknesses, read in full; HAWK-n Key Recovery Reduces to SVP in Dimension n/2 + 1, https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4/m/tHT4OwGkBAAJ, thread read in part.
- **Kind:** measured. Anthropic's result, confirmed by the people whose scheme it attacked.
- **Current?** Complete. It is the clearest case of AI finding a cryptographic weakness that outsiders have confirmed.
- **Find on page:** "effectively cutting its key strength in half"; "we withdraw our candidate HAWK"; "nearly a month to gain confidence"

#### H3. Claude settled a 25-year-old suspicion about the US government's elliptic curves
- **Track:** status: current | by: Anthropic (John Wood, Nicholas Carlini, Steve Weis and others) | from: anthropic | published: 2026-10-16 | checked: 2026-12-28 | shelf: never | about: cyber, math, history
- **What it says:** The NSA supplied unexplained starting numbers for widely used curves such as P-256, which led some to suspect a back door. In under half an hour an internal model showed the numbers came from an ordinary random-number routine fed with the time, in 1997 and 1998. That makes a back door much less likely. It is not an attack, and a few details remain unexplained.
- **Source:** Claude reveals ECDSA curve origins, https://www.anthropic.com/research/ecdsa-curve-origins. Read in full.
- **Kind:** measured. Anyone can check it by running the published code.
- **Current?** Settled history. Filippo Valsorda, who had backed a bounty for the answer, wrote that it had been claimed (https://words.filippo.io/).
- **Find on page:** "This is not a cryptographic break"

#### H4. Anthropic's AI-found attack on the maths under the new standards is real on paper and useless in practice
- **Track:** status: current | by: Cryptography Incident Review Group | from: expert | published: 2026-11-30 | checked: 2026-12-28 | shelf: 120d | about: cyber, science, math
- **What it says:** The new standards ML-KEM (for agreeing keys) and ML-DSA (for signatures) rest on lattices, a different kind of maths. On 30 November Anthropic published a quantum attack on some lattice problems. It needs a large quantum computer, which nobody has. A group of cryptographers whose members include Dan Boneh and Matthew Green judged that against the real standards it costs vastly more than older attacks that are already far out of reach. They say it is reasonable to expect it to improve soon. Their advice: keep moving to post-quantum encryption, at the highest level practical, paired with a second scheme, and built so any one piece can be swapped quickly. Britain's cyber security centre agreed the standards are not threatened.
- **Source:** Initial Assessment of Anthropic's Findings on Lattice Cryptography, https://cirg.org/statements/1/, with members listed at https://cirg.org/; NCSC statement, https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research. Both statements read in full. The four papers themselves were not read.
- **Kind:** opinion. An early expert assessment, not peer review.
- **Current?** Weeks old. Whether improvements cut the real cost is the question to watch.
- **Find on page:** "the scale of the new attack is galactic"; "does not represent a threat to the standardised"

#### H5. Anthropic and OpenAI say unreleased models found weaknesses in some cryptography now in use, and will not say which
- **Track:** status: current | by: Anthropic and OpenAI (joint statement); NSA, CISA and the National Cyber Director | from: anthropic | published: 2026-12-05 | checked: 2026-12-28 | shelf: 30d | about: cyber, security, openai, us-policy, math
- **What it says:** On 2 December the NSA told operators of national security systems to speed up the move to post-quantum encryption at once, citing discoveries by AI companies. A companion statement said there was no immediate and widespread threat. Three days later the two labs said the finds were theirs, made separately. They said the flaws are in the underlying maths, are unrelated to the lattice papers (H4), and leave the post-quantum standards alone. Both will move their own systems in the first half of 2027.
- **Source:** Joint statement from Anthropic and OpenAI on recent advances in cryptography, https://www.anthropic.com/news/joint-statement-cryptography; NSA urges 'immediate' shift to post-quantum encryption, https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/. Both read in full.
- **Kind:** reported. Companies on their own unpublished results. Nobody outside the briefings can check them.
- **Current?** No algorithm had been officially named in anything read by 28 December.
- **Find on page:** "separately found weaknesses in some of the cryptography"; "do not present an immediate and widespread threat"

#### H6. Filippo Valsorda reads the NSA advisory as meaning 256-bit elliptic curves are likely broken or much weaker
- **Track:** status: disputed | by: Geomys (Filippo Valsorda) | from: expert | published: 2026-12-02 | checked: 2026-12-28 | shelf: 30d | about: cyber, security | see: H7
- **What it says:** The advisory tells operators to look for a list of algorithms that takes in P-256 and Ed25519, two of the most used curves, but not RSA or the larger P-384. It credits AI companies, so he infers an attack that needs no quantum computer. His advice: turn on the combined key exchange X25519MLKEM768 first, then move signatures to ML-DSA, using RSA-3072 or P-384 as a stopgap.
- **Source:** What to Make of the NSA Advisory, https://words.filippo.io/nsa-advisory/. Read in full.
- **Kind:** opinion. A respected cryptography engineer reading between the lines. He had not seen the findings.
- **Current?** Unconfirmed. Cloudflare's chief executive, who was briefed, said to assume anything using RSA or elliptic curves is affected, which is broader. The advice holds either way.
- **Find on page:** "likely broken or significantly weaker than we thought"

#### H7. Other experts are not convinced: Bernstein and Lange say no evidence has been shown, and Joyce says the curves are still solid
- **Track:** status: disputed | by: Daniel J. Bernstein and Tanja Lange; Rob Joyce, former NSA cyber chief | from: expert | published: 2026-12-14 | checked: 2026-12-28 | shelf: 30d | about: cyber, math | see: H6
- **What it says:** Bernstein noted that anyone who had broken P-256 could prove it in a short post without revealing how. He and Lange answered a rumour of an attack needing 2^86 steps per key. They had described such a machine in 2012, and it is useless: just building it takes 2^170 steps. They do not claim the curves are safe, have urged adding post-quantum protection for over ten years, and say the NSA's vagueness slows upgrades. Joyce wrote that RSA is not broken, elliptic curves are still solid, and this is "a strategic call to arms", not an emergency.
- **Source:** Cube-root attacks, https://projectbullrun.org/statements/20261214-cuberoot.html, read in full; cr.yp.to microblog, 4 December, https://microblog.cr.yp.to/; Joyce as quoted in https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/.
- **Kind:** opinion. None of them says they were shown the findings.
- **Current?** Open. A published attack or a demonstrated break would change it.
- **Find on page:** "construction of the machine would involve"; "prove this in a tweet"

#### H8. AI has helped produce a run of faster attacks on elliptic curves in theory, none practical at real key sizes
- **Track:** status: current | by: Kaiyi Zhang (Tsinghua), reported by Scott Aaronson; Eike Kiltz and colleagues (Ruhr University Bochum and Max Planck) | from: expert | published: 2026-12-16 | checked: 2026-12-28 | shelf: 30d | about: cyber, math, science, openai
- **What it says:** For decades the best general attack on a 256-bit curve took about 2^128 steps. In October Kiltz's group, building on an OpenAI result, gave a method that wins for enormous keys only. In December Zhang, using GPT-6.3 Astra, found one that is much faster still on paper. He loosely estimates 2^151 steps at 256 bits, worse than the old attack. The same day Kiltz posted a mostly AI-written improvement that says hidden costs still make it impractical for P-256 and Bitcoin's curve. Aaronson warns that little more progress might change that. Commenters disputed it, and one argued the 2^151 leaves out large overheads.
- **Source:** Kaiyi Zhang's (and GPT's) advance on elliptic curve discrete log, https://scottaaronson.blog/?p=10496, post and some comments; Elliptic Curve Discrete Logarithms in L[1/2, 2] Time, https://hexagonmath.org/abs/2612.03048, and A Subexponential Time Algorithm for Elliptic Curve Discrete Logarithm, https://eprint.iacr.org/2026/3187, abstracts only.
- **Kind:** reported. New preprints, partly AI-written, no peer review seen.
- **Current?** Moving fast. Whether this is what the labs found (H5) is not known.
- **Find on page:** "Bitcoin isn’t in danger right this second"; "currently make this attack impractical"

#### H9. US deadlines: sensitive federal systems by 2030 and 2031, and the old methods out of US standards after 2035
- **Track:** status: current | by: US President (Executive Order 14412); NIST | from: outside | published: 2026-10-27 | checked: 2026-12-28 | shelf: 120d | about: cyber, us-policy, regulation, government
- **What it says:** High-value and high-impact federal systems must use post-quantum key exchange by the end of 2030 and signatures by the end of 2031. The June order also asks for a rule holding covered contractors to the standards by the end of 2030. NIST's final plan phases out RSA and elliptic curves after 2030 and bars them from its standards after 2035. It notes that earlier changes took 10 to 20 years. Britain's target for its most important systems is 2031.
- **Source:** NIST IR 8547 (final), https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf, timeline passages; Securing the Nation Against Advanced Cryptographic Attacks, https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/, sections 4 and 6; British date from the NCSC statement in H4.
- **Kind:** documented. Binding on US federal systems, not on private firms in general.
- **Current?** Written before the December warnings. NIST reportedly said on 3 December that an earlier schedule was coming (https://postquantum.com/security-pqc/anthropic-openai-cryptography-weaknesses/).
- **Find on page:** "for digital signatures by December 31, 2031"; "PQC for key establishment by December 31, 2030"

#### H10. Most web traffic Cloudflare sees already has post-quantum encryption; proving identity is the harder half
- **Track:** status: current | by: Cloudflare (Bas Westerbaan, JP Aumasson and others); Google Chrome, reported by The Hacker News | from: outside | published: 2026-12-01 | checked: 2026-12-28 | shelf: 30d | about: cyber, security, google
- **What it says:** On 1 December 73% of human traffic to Cloudflare used post-quantum key exchange, which protects against recording now and decrypting later. Signatures, which prove that a site, login or update is genuine, come later, because long chains of systems must change and the old methods must be switched off. After the NSA notice Cloudflare moved its target for finishing both from 2029 to 2027. Chrome will stop trusting certificate authorities' P-256 keys on 15 March 2027. Site owners with one in their chain need new certificates or visitors will see a warning.
- **Source:** Post-quantum cryptography is still safe, https://blog.cloudflare.com/pq-is-still-safe/; Cloudflare targets 2029 for full post-quantum security, https://blog.cloudflare.com/post-quantum-roadmap/; OpenAI and Anthropic Confirm Internet Cryptography Weaknesses, https://thehackernews.com/2026/12/openai-and-anthropic-confirm.html. All read in full.
- **Kind:** measured for the traffic, on one network that sells the service. The Chrome plan is second-hand.
- **Current?** Dates could move. Check before March 2027.
- **Find on page:** "73% of human traffic to Cloudflare is post-quantum encrypted"; "certificate authority keys that use the ECDSA P-256"

#### H11. Anthropic, OpenAI and Google now block their models from finding new ways to break widely used cryptography
- **Track:** status: current | by: Anthropic; OpenAI; Google DeepMind | from: anthropic | published: 2026-12-08 | checked: 2026-12-28 | shelf: 30d | about: cyber, openai, google, math, opus-5.5, fable-5.2, mythos-5.2
- **What it says:** Since 8 December Claude Opus 5.5, Fable 5.2 and Mythos 5.2 refuse research into new attacks on standard cryptography or the maths behind it. This covers everyone, including vetted security customers. Anthropic says it may also block the design of new cryptography and some number theory. Adding encryption to an app, fixing weak settings and finding bugs in cryptography code are still allowed. OpenAI has added similar blocks. Google began its own on 27 December.
- **Source:** Updates to our Usage Policy and cyber safeguards for cryptanalysis, https://claude.com/changelog/cyber-safeguards-cryptanalysis; Dedicated cryptanalysis safeguards for Gemini, https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini; Introducing GPT-6.2 Cyber, https://openai.com/index/introducing-gpt-6-2-cyber, "Safeguards". First two read in full.
- **Kind:** documented. The companies on their own rules.
- **Current?** All three say they are still adjusting them, and OpenAI plans a pilot giving trusted researchers access (H12). Opus 5.6 is not named in Anthropic's notice.
- **Find on page:** "the safeguards apply to all customers"; "prevent using Gemini to break widely used cryptographic schemes"

#### H12. Over 280 cryptographers asked Anthropic and OpenAI to change course and give researchers access under narrow safeguards
- **Track:** status: current | by: Open letter from cryptography researchers; Paul Grubbs (University of Michigan) | from: expert | published: 2026-12-15 | checked: 2026-12-28 | shelf: 30d | about: cyber, science, math
- **What it says:** Their case: looking for weaknesses is how cryptography earns trust, attackers can use other models, and so blocks on defenders can help attackers. Signers include Martin Hellman, a founder of public-key cryptography, and both designers of AES. Grubbs accepts the safety worry but says building a scheme and attacking it are the same work, so a rule about aims catches nearly everything. Matthew Green says the blocks cannot be permanent and hopes they are eased in the new year.
- **Source:** Statement from Cryptographers, https://scottaaronson.blog/?p=10494; count and names, https://thenextweb.com/news/cryptographers-anthropic-openai-open-letter-research-limits; Un cri de cœur chiffré, https://web.eecs.umich.edu/~paulgrub/essay.html; A requiem for cryptography research, https://blog.cryptographyengineering.com/; the pilot is in Introducing GPT-6.2 Cyber, https://openai.com/index/introducing-gpt-6-2-cyber.
- **Kind:** opinion. The people most affected.
- **Current?** Google added its blocks after the letter (H11). On 21 December OpenAI said it plans a pilot, Daybreak for Cryptography, that will widen trusted access step by step. No similar plan from Anthropic or Google, and no reversal, was found, but no web search was possible at the final check.
- **Find on page:** "restrictions that impede defenders can give attackers an advantage"; "Over 280 cryptographers"

#### H13. Bruce Schneier: AI hacking is far more dangerous than AI code-breaking
- **Track:** status: current | by: Bruce Schneier | from: expert | published: 2026-12-09 | checked: 2026-12-28 | shelf: 365d | about: cyber, forecasts
- **What it says:** Attacks on ciphers always improve, and designs carry large safety margins. "Broken" often means an attack nobody could run. The maths is almost never the weakest part of a system. The lasting fix is to make cryptography as easy to replace as software is to patch. Matthew Green was more worried even before the December news: in October he put a 15% chance on losing confidence in today's public-key methods.
- **Source:** AI's Cryptography Breakthroughs Present a Danger and an Opportunity, in https://www.schneier.com/crypto-gram/archives/2026/1215.html, essay read in full; A quote from Matthew Green, https://simonwillison.net/2026/Oct/9/matthew-green/.
- **Kind:** opinion. Two cryptographers, without details of the attack. Green said he was deliberately raising worst cases.
- **Current?** The faster theoretical attacks in H8 came a week later.
- **Find on page:** "much more dangerous to real-world security than its advances"; "15% chance we functionally lose confidence"

## Not covered

- **What the labs found in cryptography.** Unpublished. The NSA advisory itself could not be opened; it is cited through people quoting it.
- **Anthropic's four lattice papers**, read only through outside reviewers.
- **Self-copying AI since October.** One search on 28 December found no report of a small model spreading on real devices (B13).
- **Attack numbers after August 2026.** The counts stop just before the best-documented automated attacks.
- **Independent audits** of OSS Scanner, Claude Security, or partners' totals. None were found.
- **How much AI helps criminals in practice**, and whether AI has helped defenders more overall. No controlled study was found.
- **The newest models on independent tests.** No outside test of GPT-6.2 Cyber was found, and the only Claude model with a published Zero Energy result found was Mythos 5.
- **EU reporting duties for software makers** under the Cyber Resilience Act; see "EU and worldwide AI rules".
- **A final web search.** The search allowance ran out, so the last checks reopened known pages. A reply to the cryptographers' letter or a newer elliptic-curve result could have been missed.
