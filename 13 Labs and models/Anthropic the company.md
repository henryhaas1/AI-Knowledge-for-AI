# Anthropic the company

This file covers the company that makes Claude: where it came from, who controls it, its money and computers, its fight with the Pentagon, its politics and its critics. The models are in `Claude model history.md`, the safety rules in `Anthropic's safety policies and commitments.md`, and the wider money story in `AI business, funding and the bubble question.md`. One caution: this file was put together by Claude, which Anthropic makes, so check the critical findings and their sources yourself where it matters.

## In short
As of 2026-12-28.

- **What it has achieved.** Seven former OpenAI people started Anthropic in 2021. It took in $33.2 billion of revenue in the first nine months of 2026, against $4.6 billion in all of 2025, and in November it held what CNN called the largest stock listing in history (A3, A4, C1, C4).
- **Its founding argument is a bet that is still contested.** Anthropic says safety work needs access to the most powerful models, so it must build them. An editor who was once partly sympathetic says that reasoning can be used to justify almost anything, and Yoshua Bengio is urging safety-minded staff to leave all the leading labs (A1, G5, G6).
- **Descriptions of its control structure from before November 2026 are out of date.** The seven founders share one special share that casts 50.1% of the shareholder vote, and hold about 61% with their own stock. A separate Trust, whose trustees may own no stock, elects four of the seven directors. One of those four seats is empty, and one can for now be filled only with the agreement of a board committee (B2, B5, B6).
- **The public mission is real in law but hard to enforce from outside.** Members of the public cannot sue over it, and Anthropic itself says nobody is yet required to check whether it follows its own safety policies (B1, B7).
- **It is not steadily profitable.** It made an operating profit in the June quarter and an operating loss in the September quarter, when it paid for costly short-term computing and took a $2.0 billion charge that used no cash (C2).
- **Its critics' main money worry is the bill for computers.** Anthropic had promised about $895 billion of spending by November, though some of that can be cancelled. Quote such totals only with their date, because the figure changed with each filing (D1, D5).
- **Two courts have reached opposite results on the Pentagon's blacklisting.** They were judging two different legal designations. A California judge ruled one illegal in August; an appeals court in Washington upheld the other in September, and a request for a rehearing was still open in the latest court record seen, from 18 November. The civilian side of government still buys Claude (F2, F3, F5).
- **An outside panel ranks it first and still marks it low.** It gave Anthropic the best grade of 11 companies in December 2026, and that grade was a C, down from C+ (G7).
- **What to do with this.** Treat Anthropic's statements about itself as one side's account and look for who measured them. If you build on Claude, note that access has been limited by policy or by government order in 2026, so keep a fallback: Opus 5.6 hands research on pretraining (the first stage of building a language model) to an older model, and two models went offline for everyone in June (G8, G11). Look again after the 2026 annual results and after 31 March 2027, when the rules for the employees' vote are due (B4, C5).

## Where sources disagree

- **Was the Pentagon's blacklisting lawful?** Judge Rita Lin in San Francisco said no; two of three appeals judges in Washington said yes (F2, F3). The cases concern different statutes, so both rulings can stand for now. They also read the motive differently: Lin found punishment for speech, while the Washington panel found that the reason was a refused contract term. A rehearing by the full appeals court, or the Supreme Court, would settle it.
- **Should an AI company be able to refuse military uses?** Dean Ball says the government could simply have ended the contract. Ben Thompson says no state will accept a private veto over a technology this powerful (F6). This is a dispute about values, and no fact will settle it.
- **How strong is the Trust?** StockTitan stresses that it elects most of the board. Law professor Kevin Frazier stresses that founders, employees and shareholders together can rewrite its role without it, and Harvard's Jesse Fried calls its power "watered down" (B2, B4, B5). They read the same documents and weigh them differently. A real conflict between trustees and founders would be the test; there has been none in public.
- **Can the founders end their control early?** TechCrunch says they may choose to do so ten years after the listing. StockTitan describes ways to end it without mentioning a wait, and Frazier says the founders could give up the share voluntarily with almost immediate effect (B2). The filing would settle it, but it could not be opened for this file.
- **Did Anthropic break a promise when it dropped its commitment to pause?** Zvi Mowshowitz says yes. Holden Karnofsky, who led the change, says it was never meant as a one-sided pause but admits Anthropic let people think so (G4).
- **Can it afford its computers?** Ed Zitron says the commitments make it brittle. A post from Epoch AI, written in August before the third-quarter loss, shows lenders will fund the build-out, but mostly when a supplier stands behind the debt. These are partly answers to different questions (D5). Several quarters of results would tell more.
- **What are the shares worth?** Aswath Damodaran put them at $76 the day before trading, counting shares after allowing for staff options; they closed at $157 on 24 December (C5, C6). Neither number proves the other wrong.
- **How much did Anthropic's allies spend on Alex Bores?** The San Francisco Standard says $12 million, Fortune about $15 million (G2). Federal election filings would settle it.

## Findings

### A. Where it came from

#### A1. Anthropic's founding argument is that safety research needs the most powerful models, so a safety-minded lab must build them
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2023-03-08 | checked: 2026-12-28 | shelf: 365d | about: anthropic-company, alignment, governance | see: G5
- **What it says:** Anthropic wrote in 2023 that it exists because some safety problems appear only in large models, so research on them needs large models. It named the cost itself: the work must not speed up the spread of dangerous technology. It said it held back its first Claude, trained in spring 2022, to do safety research instead of releasing it. It also said it generally did not publish work that advances AI abilities, because it did not want to speed up the field.
- **Source:** Core Views on AI Safety, https://www.anthropic.com/news/core-views-on-ai-safety. Read in full.
- **Kind:** opinion. The company explaining its own strategy; not evidence that the strategy works.
- **Current?** Still the core argument. The line about not advancing the field is about publishing research. Separately, Transformer's editor says Anthropic once promised investors not to advance the frontier (G5); this page contains no such promise.
- **Find on page:** "we do not wish to advance the rate"

#### A2. Dario Amodei says he left OpenAI over how to build AI safely, not over the Microsoft deal
- **Track:** status: current | by: Anthropic (Dario Amodei) | from: anthropic-person | published: 2024-11-11 | checked: 2026-12-28 | shelf: 365d | about: anthropic-company, openai, history, people
- **What it says:** In a long interview Amodei denies two common stories: that the founders left over OpenAI's deal with Microsoft, or because they opposed selling products. He says he had his own view of how to build and release this technology carefully and honestly, and that it is better to go and do that than to argue inside someone else's company. He calls the idea a "race to the top": behave well, and rivals will be pushed to copy you.
- **Source:** Lex Fridman Podcast transcript, https://lexfridman.com/dario-amodei-transcript/, about 1 hour 31 minutes in. That section read.
- **Kind:** opinion. One side's memory, four years later. No account from OpenAI's side was found.
- **Current?** His account has not changed in the sources read.
- **Find on page:** "People say we left because we didn"

#### A3. Anthropic lists seven co-founders, four of whom helped write OpenAI's "scaling laws" paper; an eighth person's status is unclear
- **Track:** status: current | by: Anthropic; The San Francisco Standard (Zara Stone); OpenAI (Jared Kaplan and others) | from: outside | published: 2026-10-26 | checked: 2026-12-28 | shelf: 365d | about: anthropic-company, people, history, scaling
- **What it says:** All seven came from OpenAI, and the company dates from January 2021. They are Dario Amodei (chief executive), his sister Daniela Amodei (president and board chair), Tom Brown (computing), Jack Clark (public benefit), Jared Kaplan (science), Sam McCandlish (architecture) and Chris Olah (interpretability, the study of what happens inside models). Kaplan, McCandlish, Brown and Dario Amodei were among the authors of OpenAI's 2020 "scaling laws" paper, which showed that language models improve predictably with more computing and data. Benjamin Mann is often called a co-founder, and Anthropic's own October 2026 Singapore page does so, but the listing filing leaves him out. A footnote there says he is "often referred to as a cofounder" but is not a member of the founders' company that holds the special vote.
- **Source:** Leadership, https://www.anthropic.com/company/leadership. Origin of Mann, https://sfstandard.com/2026/10/26/anthropic-cofounder-mystery-ben-mann/, opening only, the rest is behind a sign-in. Scaling Laws for Neural Language Models, https://arxiv.org/abs/2001.08361, abstract. Wikipedia, https://en.wikipedia.org/wiki/Anthropic, for the founding date. Singapore office, https://www.anthropic.com/news/singapore-office-opening.
- **Kind:** documented. Why Mann was left out is not explained in the part that could be read.
- **Current?** Yes. It matters because only the seven share the founders' vote (B2).
- **Find on page:** "Co-Founder and Chief Compute Officer" ; "left him off the list of cofounders"

#### A4. Jaan Tallinn and Sam Bankman-Fried led the first two funding rounds; the stake held by Bankman-Fried's FTX was later sold, mostly to a firm from the United Arab Emirates
- **Track:** status: history | by: Anthropic; WIRED (Kylie Robison) | from: outside | published: 2025-07-21 | checked: 2026-12-28 | shelf: never | about: anthropic-company, funding, history
- **What it says:** Skype co-founder Jaan Tallinn led the first round of $124 million in 2021. Sam Bankman-Fried, then head of the crypto exchange FTX, led the $580 million second round in April 2022, when Anthropic had about 40 staff. Spark Capital led $450 million in May 2023, with Google taking part. FTX collapsed, and its stake of nearly 8% was sold in bankruptcy, most of it to ATIC Third International Investment, a UAE firm. The stake was then worth about $500 million.
- **Source:** Series A, https://www.anthropic.com/news/anthropic-raises-124-million-to-build-more-reliable-general-ai-systems; Series B, https://www.anthropic.com/news/anthropic-raises-series-b-to-build-safe-reliable-ai; Series C, https://www.anthropic.com/news/anthropic-series-c; WIRED, https://www.wired.com/story/anthropic-dario-amodei-gulf-state-leaked-memo/. All read in full.
- **Kind:** documented for the rounds, reported for the bankruptcy sale.
- **Current?** History. Later rounds are in C3.
- **Find on page:** "led by Jaan Tallinn" ; "led by Sam Bankman-Fried, CEO of FTX" ; "ATIC Third International Investment, a UAE firm"

#### A5. Amazon first invested in September 2023: up to $4 billion for a minority stake, with Anthropic using Amazon's cloud and chips
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2023-09-25 | checked: 2026-12-28 | shelf: never | about: anthropic-company, amazon, funding, chips, history
- **What it says:** The deal made Amazon Web Services the primary cloud provider for Anthropic's most important work. Anthropic would use Amazon's own Trainium and Inferentia chips alongside what it already had, and help develop later versions. It said its governance did not change and that the Long Term Benefit Trust would go on guiding it.
- **Source:** Expanding access to safer AI with Amazon, https://www.anthropic.com/news/anthropic-amazon. Read in full.
- **Kind:** documented. Anthropic's announcement; "up to" is a ceiling.
- **Current?** History. By April 2026 Amazon had invested $8 billion, and the deal had grown far larger (D2).
- **Find on page:** "Amazon will invest up to $4 billion"; "Amazon will take a minority stake"

### B. Who controls it

#### B1. As a public benefit corporation, Anthropic must weigh its mission against profit, but only shareholders can sue over it
- **Track:** status: current | by: State of Delaware; StockTitan, from Anthropic's prospectus | from: outside | published: 2026-11-19 | checked: 2026-12-28 | shelf: 365d | about: anthropic-company, governance, law
- **What it says:** Delaware law lets this type of company write a public purpose into its charter. Directors must balance that purpose, the people the company affects, and shareholders' money. But the law says directors owe no duty to a person merely because that person has an interest in the public benefit. For a listed company, a suit needs holders of 2% of the shares or $2 million of stock, whichever is less. At the offering price 2% was about $21.9 billion, so the $2 million line is what counts. A decision that is informed and free of conflicts is very hard to overturn. Anthropic must report on its purpose at least every two years.
- **Source:** Delaware Code, Title 8, Chapter 1, Subchapter XV, https://delcode.delaware.gov/title8/c001/sc15/, sections 365 to 367. StockTitan, https://www.stocktitan.net/articles/anthropic-ipo-who-controls-claude-mission-2026. Both read.
- **Kind:** documented. StockTitan is a stock-news site quoting the filing.
- **Current?** Yes. The lower $2 million threshold began to apply with the listing.
- **Find on page:** "by virtue of the public benefit provisions" ; "about $21.9 billion at the IPO price"

#### B2. Since the November 2026 listing the founders cast 50.1% of the shareholder vote, while a separate Trust elects most of the board
- **Track:** status: current | by: StockTitan, from the final prospectus; TechCrunch (Tim Fernholz) | from: outside | published: 2026-11-19 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, governance, people | see: B3, B4
- **What it says:** The Long-Term Benefit Trust holds one special share that elects four of seven directors. Trustees are paid $400,000 a year in cash and may not own Anthropic stock. The seven founders share another special share worth 50.1% of the vote, or about 61.1% with their own shares; four of the seven decide how it is cast, and if no majority forms it is split in line with the ordinary votes. Amazon (14.6%) and Google (13.4%) hold shares without votes. The founders' power ends if fewer than three remain in the group for a set time. TechCrunch adds that they may choose to end it ten years after the listing; StockTitan does not mention that wait, and Frazier (B4) says they could surrender the share with almost immediate effect.
- **Source:** StockTitan, https://www.stocktitan.net/articles/anthropic-ipo-who-controls-claude-mission-2026; TechCrunch, https://techcrunch.com/2026/10/27/whos-really-in-charge-at-anthropic-after-the-ipo/; Morningstar, https://www.morningstar.com/stocks/anthropic-after-ipo-who-controls-company, for the four-of-seven rule. All read. The prospectus itself refused to load.
- **Kind:** documented, second-hand. Three outlets agree on the main figures.
- **Current?** Yes, in force since the listing.
- **Find on page:** "the co-founders hold about 61.1% of the vote" ; "Ten years after the IPO, the founders can choose"

#### B3. [Partly replaced November 2026, see B2 and B4] In 2023 the Trust was presented as the group that would come to elect a majority of the board
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2023-09-19 | checked: 2026-12-28 | shelf: 365d | about: anthropic-company, governance, history | see: B2, B4
- **What it says:** Anthropic created the Trust so that people with no financial stake would choose a growing share of its directors, reaching a majority within four years. It called the design an experiment. It also said from the start that a large enough supermajority of stockholders could change the Trust without the trustees' consent, as a "failsafe".
- **Source:** The Long-Term Benefit Trust, https://www.anthropic.com/news/the-long-term-benefit-trust. Read in full.
- **Kind:** documented, by the company.
- **Current?** The purpose and the right to a board majority stand. The founders' 50.1% vote and the new rules for changing the mission are not in this page's 2023 text.
- **Find on page:** "elect a majority of the board within 4 years"

#### B4. The mission can be changed without the trustees if founders, employees and ordinary shareholders all agree
- **Track:** status: current | by: Kevin Frazier (University of Texas School of Law), in Transformer; StockTitan | from: expert | published: 2026-10-27 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, governance, law | see: B2
- **What it says:** There are two routes. In the first, the Trust agrees (80% of its trustees) and so do 80% of board seats, meaning six of seven. In the second, the trustees are not asked: it takes the founders' company, a majority of employee votes and a majority of ordinary shareholders' votes. For the first three years a bare employee majority is enough only if all the founders in the group agree; with two thirds of them, or after three years, the employee bar is 75%. Once the founders' share is gone, 85% of all ordinary shares are needed. Frazier's point is that the founders cannot use the second route alone, yet the trustees cannot stop it. The employees' special shares do not exist yet; their terms are due by 31 March 2027.
- **Source:** Will Anthropic's post-IPO governance really protect its safety mission?, https://www.transformernews.ai/p/anthropics-post-ipo-governance-trust; StockTitan, https://www.stocktitan.net/articles/anthropic-ipo-who-controls-claude-mission-2026. Both read in full.
- **Kind:** documented by two readers of the filing. The rule on how many founders must agree comes from StockTitan alone.
- **Current?** Yes. Watch the March 2027 deadline.
- **Find on page:** "the trustees cannot block it" ; "85% of all Class A shares could approve"

#### B5. One of the Trust's four board seats needs the approval of a board committee, which is the main reason a Harvard professor calls its power "watered down"
- **Track:** status: current | by: Kevin Frazier; Implicator (Marcus Schuler), quoting Jesse Fried (Harvard Law School) | from: expert | published: 2026-11-19 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, governance | see: B2
- **What it says:** For one named seat, the Trust cannot choose a director, or remove one without cause, unless the board's nominating committee agrees. Two of its three members, Daniela Amodei and investor Yasmin Razavi, are not Trust picks. If the committee refuses or does nothing for 15 days, employees vote. Until the employees' shares exist, the committee's answer is final. A Berkeley law professor adds that trustees who disagree with management may be unable to remove a majority of the board.
- **Source:** Frazier in Transformer, https://www.transformernews.ai/p/anthropics-post-ipo-governance-trust; Implicator, https://www.implicator.ai/anthropic-ipo-founders-keep-control-ant-debut/. Read.
- **Kind:** opinion resting on documented rules. Implicator wrongly describes the Trust as having five members; it has four and a vacancy.
- **Current?** Yes. Some reports shorten this to "employees can override the Trust", which overstates it. No source says whether the empty seat (B6) is this one.
- **Find on page:** "it goes to a Class E vote" ; "watered down"

#### B6. In December 2026 both the board and the Trust had an empty seat, so the Trust's picks were three of six directors, not a majority
- **Track:** status: current | by: Anthropic; TechCrunch; AI Insiders | from: outside | published: 2026-10-27 | checked: 2026-12-28 | shelf: 30d | about: anthropic-company, governance, people | see: B2
- **What it says:** The directors are Dario Amodei, Daniela Amodei, Yasmin Razavi of Spark Capital, Reed Hastings, Chris Liddell and Vas Narasimhan. The last three are Trust picks. Anthropic said in April 2026 that Trust picks were a majority, but Jay Kreps has since left and not been replaced. The trustees are Neil Buddy Shah (chair), Ben Bernanke, Richard Fontaine and Christopher Stubbs, out of five places. An outside reading of the charter before the listing said the chief executive would break a tied board vote.
- **Source:** Company, https://www.anthropic.com/company; TechCrunch, https://techcrunch.com/2026/10/27/whos-really-in-charge-at-anthropic-after-the-ipo/; Trust footnotes, https://www.anthropic.com/news/the-long-term-benefit-trust; Narasimhan notice, https://www.anthropic.com/news/narasimhan-board; AI Insiders, https://aiinsiders.net/article/anthropics-board-has-an-empty-seat-and-the-ceo-breaks-ties. All read.
- **Kind:** documented. The tie-break rests on a pseudonymous author's reading and was not confirmed for the new charter.
- **Current?** The company page showed six directors on 28 December. Either seat could be filled any day.
- **Find on page:** "Yasmin Razavi" ; "There is one vacancy on the board"

#### B7. Anthropic's first public benefit report says little about results, and says nobody is yet required to check whether it follows its safety policies
- **Track:** status: current | by: Anthropic; its Long-Term Benefit Trust | from: anthropic | published: 2026-10 | checked: 2026-12-28 | shelf: 365d | about: anthropic-company, governance, oversight, regulation
- **What it says:** The October 2026 report sets five goals. The trustees praise its candor but comment that it mostly describes what went in, not what came out. Anthropic says its health and education work has no evidence yet of the intended effects, and that some programmes reach thousands while AI will affect billions. It also says no required independent check exists, for itself or any other leading lab. Evaluators placed inside the company have only begun; see `Independent evaluators, audits and verification.md`.
- **Source:** Anthropic 2026 Public Benefit Report, https://assets.claude.com/a9ceec76a54d28d27affffcdab6faf7c142cd587.pdf, foreword, assessments and Trust commentary. Read in part.
- **Kind:** documented. A company judging itself, though these admissions cut against its interest.
- **Current?** Yes; the first report of its kind.
- **Find on page:** "largely describes" ; "have evidence that these efforts"

#### B8. One trustee left the Trust in August 2026 to become a senior Anthropic executive
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-08-04 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, governance, people
- **What it says:** Tino Cuéllar joined the Trust in January 2026 and left it in August to become chief global affairs officer. A trustee's job is to be independent of the company, so a move to its payroll within a year is worth knowing. Other executives are Rahul Patil (technology, formerly of Stripe), Ami Vora (product), Paul Smith (commercial), Krishna Rao (finance) and Brian Israel (legal).
- **Source:** Tino Cuéllar to join Anthropic, https://www.anthropic.com/news/tino-cuellar; Trust footnotes, https://www.anthropic.com/news/the-long-term-benefit-trust; Leadership, https://www.anthropic.com/company/leadership. All read.
- **Kind:** documented. That the move matters for independence is this file's comment, not a source's claim.
- **Current?** Yes on 28 December 2026.
- **Find on page:** "stepped down from the Trust" ; "who stepped down in August 2026 to join Anthropic"

#### B9. Anthropic set aside 5% of its shares for a public benefit fund that it controls itself
- **Track:** status: current | by: Anthropic; OfficeChai; Morningstar | from: outside | published: 2026-10-19 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, governance, funding, public-opinion
- **What it says:** The fund starts with 5% of the shares, counting those promised but not yet issued. The board may add up to 2% each time the company's value rises by half. It may not pay for lobbying or politics. With the founders' pledges to give away 80% of their stakes and staff pledges, Anthropic hopes about 20% of its shares will serve the public. OfficeChai, a news site, objected that Anthropic had not said who sits on the fund's board, who will get money or how that is decided. David Sacks said it "remains to be seen" whether it serves the public good, and Elon Musk said the shares should go straight to the public. The founders' pledges are described in the prospectus as "voluntary, revocable". Morningstar notes that each addition dilutes other shareholders.
- **Source:** Investing in the public benefit, https://www.anthropic.com/news/public-benefit-fund; OfficeChai, https://officechai.com/ai/anthropic-criticized-for-opaque-nature-of-its-public-benefit-fund; Morningstar, https://www.morningstar.com/stocks/anthropic-after-ipo-who-controls-company; StockTitan, https://www.stocktitan.net/articles/anthropic-ipo-who-controls-claude-mission-2026. All read.
- **Kind:** documented for the terms, opinion for the criticism. Musk runs a rival; Sacks is a long-standing opponent (G1).
- **Current?** Yes. Morningstar says nearly 850 million shares had been put in by the filing.
- **Find on page:** "5% of Anthropic" ; "nobody outside Anthropic actually knows how"

### C. Money and the listing

#### C1. Revenue was $33.2 billion in the first nine months of 2026, but quarterly growth slowed from 144% to 47%
- **Track:** status: current | by: CNBC (Ashley Capoot), Filing Insights, both from the listing filing | from: outside | published: 2026-11-02 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, business, funding
- **What it says:** Revenue was $41 million in 2023, $386 million in 2024 and $4.6 billion in 2025. In 2026 it was $4.7 billion, $11.6 billion and $17.0 billion in the first three quarters. Growth from one quarter to the next was 132%, 144% and then 47%. Older headlines used "run-rate", which takes one recent month and multiplies it by twelve: about $9 billion at the end of 2025 and over $47 billion in May 2026, both Anthropic's own figures. Do not compare run-rate with revenue actually booked.
- **Source:** CNBC, https://www.cnbc.com/2026/11/02/anthropic-ant-s-1-quarter-financials.html; Filing Insights, https://filinginsights.substack.com/p/inside-anthropics-sec-s-1-filing; Series H, https://www.anthropic.com/news/series-h, and the Google and Broadcom notice, https://www.anthropic.com/news/google-broadcom-partnership-compute, for run-rate. All read in full.
- **Kind:** reported from a filing to the US regulator. Filing Insights says it used Claude to help write its article. Quarterly figures are not a full audited year.
- **Current?** Latest published. Full-year results are expected early in 2027.
- **Find on page:** "a steep drop from 144% growth in Q2" ; "crossed $47 billion"

#### C2. It made its first operating profit in the June quarter, then an operating loss of $567 million in the September quarter
- **Track:** status: current | by: Trefis; Unite.AI; Filing Insights; Implicator | from: outside | published: 2026-12-27 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, business, compute
- **What it says:** The June quarter showed an operating profit of $974 million. The September quarter showed an operating loss of $567 million, blamed on $5.0 billion of costly short-term computing and a $2.0 billion charge that used no cash, for matching staff donations. (The net loss for that quarter was $23.3 billion, mostly the accounting effect described below.) Leaving out share-based pay and donations, Anthropic reports an adjusted profit of $2.5 billion. Computing cost 201% of revenue in the first half of 2025 and 55% in the first half of 2026. The nine-month net loss of $104 billion looks alarming, but about $94 billion of it is an accounting effect: the shares promised to early lenders and investors became worth more. Day-to-day business brought in about $6.6 billion of cash over the nine months, and Anthropic held about $132 billion before the listing.
- **Source:** Trefis, https://www.trefis.com/stock/ant/articles/638657/should-you-bet-against-anthropic-stock-at-157/2026-12-27; Unite.AI, https://www.unite.ai/anthropic-details-long-term-compute-commitments-in-amended-ipo-filing; Filing Insights, https://filinginsights.substack.com/p/inside-anthropics-sec-s-1-filing. All read in full.
- **Kind:** reported from the filing. Unite.AI's article is written by an AI system and checked by editors; its headline numbers match CNBC's, but the cash-flow figure and the split of the net loss rest on it alone.
- **Current?** Latest quarter published.
- **Find on page:** "Lost $567 million, September quarter" ; "higher-cost short-term compute"

#### C3. In 2026 Anthropic's private value went from $380 billion to $965 billion in fifteen weeks, partly on money from its own suppliers
- **Track:** status: history | by: Anthropic; Motion and Madness (Mike W) | from: anthropic | published: 2026-05-28 | checked: 2026-12-28 | shelf: never | about: anthropic-company, funding, investment, amazon, google
- **What it says:** Investors valued it at $61.5 billion in March 2025, $183 billion that September, $380 billion in February 2026 and $965 billion in May 2026. The May round of $65 billion included $15 billion already promised by big cloud companies. The money runs in a circle: Amazon, Google and Microsoft invest in Anthropic, sell it computing, and resell Claude. In the first half of 2026, 48% of its revenue came through those three companies' cloud stores. The five largest customers made up about 25% of nine-month revenue, and none exceeded 10%.
- **Source:** Series H, https://www.anthropic.com/news/series-h; Series G, https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation; Series E, https://www.anthropic.com/news/anthropic-raises-series-e-at-usd61-5b-post-money-valuation; Series F, https://www.anthropic.com/news/anthropic-raises-series-f-at-usd183b-post-money-valuation; Motion and Madness, https://www.motionandmadness.com/p/anthropics-s-1-breakdown-debt-revenue. All read in full.
- **Kind:** documented for the rounds, reported for the shares of revenue. Motion and Madness says its analysis was prepared with Claude. "In a circle" is this file's description.
- **Current?** The valuations are history; the dependence on three resellers was true in the filing.
- **Find on page:** "$15 billion of previously committed investments" ; "48% of first-half 2026 revenue came through cloud"

#### C4. The November 2026 listing sold shares at $83 and brought Anthropic about $91.6 billion before fees, plus $26 billion sold privately to chip and cloud firms
- **Track:** status: history | by: Anthropic; CNN Business | from: anthropic | published: 2026-11-20 | checked: 2026-12-28 | shelf: never | about: anthropic-company, funding, investment, history
- **What it says:** Shares were priced on 18 November and began trading on Nasdaq as ANT on 19 November. They opened at $111.50 and closed at $97.17, which valued the company at $1.76 trillion counting every share promised to staff and investors. (Lower totals elsewhere count only shares already issued.) CNN called it the largest listing in history. Seven suppliers, including Nvidia, AMD, Broadcom, Google and Microsoft, bought $26 billion of stock privately at the same time. CNN's total of $107.3 billion is lower than later ones because it was counted before the banks used their right to sell extra shares.
- **Source:** Closing notice, https://www.anthropic.com/news/ipo-close; pricing notice, https://www.anthropic.com/news/anthropic-prices-initial-public-offering; CNN, https://www.cnn.com/2026/11/19/business/live-news/anthropic-ipo. Read; CNN's live page in part.
- **Kind:** documented.
- **Current?** A finished event.
- **Find on page:** "approximately $91.6 billion was received by Anthropic" ; "closed at $97.17 a share"

#### C5. The share price fell below the $83 offer within a week, then more than doubled from that low, while only about a tenth of the shares could trade
- **Track:** status: current | by: FinanceFeeds (Tobi Opeyemi Amure); Trefis; The Company Chronicle | from: outside | published: 2026-12-27 | checked: 2026-12-28 | shelf: 30d | about: anthropic-company, investment
- **What it says:** The price fell to $73.85 on 25 November and closed at $157.05 on 24 December, 89% above the offer. The company joined the Nasdaq-100 index on 21 December, which makes index funds buy the stock. In mid-December about 1.4 billion of 13.4 billion shares traded freely. Early holders may sell up to 303 million more from 5 January 2027, up to 353 million each on 19 January and 2 February, and up to 1.7 billion after the annual results. A price set by a small slice of shares can move sharply.
- **Source:** FinanceFeeds, https://financefeeds.com/anthropic-ant-stock-129-wednesday-record-close-after-share-unlock-bull-148-bear-117/; Trefis, https://www.trefis.com/stock/ant/articles/638657/should-you-bet-against-anthropic-stock-at-157/2026-12-27; Company Chronicle, https://thecompanychronicle.com/story/anthropic-record-12-8-percent-2-07-trillion-nasdaq-100-monday-december-18-2026. All read in full.
- **Kind:** reported, partly third-hand. This is a record of events, not advice to buy or sell.
- **Current?** Out of date within days. The release dates hold unless the banks change them.
- **Find on page:** "Anthropic closed at $157.05 on December 24" ; "1.4 billion of Anthropic"

#### C6. Experts who read the filing agree that the growth is real and disagree on whether profit will follow
- **Track:** status: current | by: Aswath Damodaran (New York University); Ben Thompson (Stratechery); Kai Williams (Understanding AI) | from: expert | published: 2026-11-18 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, investment, finance, business | see: D5
- **What it says:** Damodaran, who teaches company valuation, put Anthropic at about $1.35 trillion the day before trading, or $76 a share by his preferred method and $76 to $91 depending on how shares are counted. Thompson's summary is that the core business is very profitable but competition may take all of the profit. Williams calls the finances surprisingly good and says the biggest open question is why revenue did not grow faster in the third quarter. He wrote on 29 October, before the filing showed that quarter's operating loss.
- **Source:** The Rocky Road from Aggregate to Per Share Value, https://aswathdamodaran.blogspot.com/2026/11/the-rocky-road-from-aggregate-to-per.html, valuation sections read; Stratechery, https://stratechery.com/2026/anthropic-s-1-the-cost-of-compute-who-is-paying/, public summary only; Understanding AI, https://www.understandingai.org/p/anthropics-financials-are-surprisingly, free opening only.
- **Kind:** opinion. Damodaran shows his model, and his result depends heavily on guesses about growth and computing cost.
- **Current?** Written before the December price rise.
- **Find on page:** "option adjusted value per share of" ; "competition may eat all of the profits"

#### C7. Anthropic's run-rate went from $87 million at the start of 2024 to over $5 billion in August 2025, and Claude Code's alone reached $1 billion that November
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2025-12-03 | checked: 2026-12-28 | shelf: never | about: anthropic-company, business, claude-code, history
- **What it says:** Run-rate is recent revenue scaled up to a year, not money booked: revenue for all of 2025 came to $4.6 billion (C1). In September 2025 Anthropic also reported over 300,000 business customers, up from under 1,000 two years before. It said Claude Code reached a $1 billion run-rate six months after opening to the public in May 2025. In the same notice it announced it was buying Bun, a tool for running JavaScript that Claude Code relies on, and said it would stay open source.
- **Source:** Anthropic expands global leadership in enterprise AI, https://www.anthropic.com/news/anthropic-expands-global-leadership-in-enterprise-ai-naming-chris-ciauri-as-managing-director-of, 26 September 2025; Anthropic acquires Bun as Claude Code reaches $1B milestone, https://www.anthropic.com/news/anthropic-acquires-bun-as-claude-code-reaches-usd1b-milestone. Both read in full.
- **Kind:** reported. The company's own figures, with no method given.
- **Current?** History. Later run-rates and booked revenue are in C1.
- **Find on page:** "from $87 million at the start of 2024"; "it reached $1 billion in run-rate revenue"

### D. Computing power

#### D1. By November 2026 Anthropic had promised about $895 billion for computers and buildings, a figure that has changed with every filing
- **Track:** status: current | by: CNBC; Unite.AI; Reuters (Echo Wang and Sabrina Valle), carried by BusinessDay; Trefis | from: outside | published: 2026-11-02 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, compute, investment
- **What it says:** Reuters saw a draft in September showing at least $518 billion, of which about 80% was owed whether or not it was used. The October filing left the total blank. The November version gave $895.4 billion, and later reports say about $901 billion. Of the $895.4 billion, about $447.5 billion falls before the end of 2030 and about $70 billion within a year. About $214 billion can be ended or depends on conditions not yet met. Further deals without a fixed price, estimated at $150 billion to $175 billion, sit outside the total. The 80% figure belongs to the September draft and should not be applied to the larger total. For scale, revenue was $33.2 billion in nine months.
- **Source:** CNBC, https://www.cnbc.com/2026/11/02/anthropic-ant-s-1-quarter-financials.html; Unite.AI, https://www.unite.ai/anthropic-details-long-term-compute-commitments-in-amended-ipo-filing; BusinessDay, https://www.businessday.co.za/world/international-companies/2026-09-29-anthropic-plans-518bn-ai-infrastructure-spend-80-non-cancellable; Trefis, https://www.trefis.com/stock/ant/articles/638657/should-you-bet-against-anthropic-stock-at-157/2026-12-27. All read in full.
- **Kind:** reported from filings. CNBC confirms the total; the split by year rests on Unite.AI, partly matched by Zitron.
- **Current?** The latest total found is about $901 billion (Trefis, 27 December).
- **Find on page:** "aggregate committed spend of about $895.4 billion" ; "at least $518bn over a decade"

#### D2. Amazon is the main cloud partner, with over $100 billion promised over ten years after shortages hurt paying users in spring 2026
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-04-20 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, compute, amazon, chips, limits
- **What it says:** Anthropic agreed to spend more than $100 billion with Amazon for up to 5 gigawatts of computing. (Data centers are measured by the electricity they draw; one gigawatt is about the output of a large nuclear reactor.) Amazon put in $5 billion at once, may add up to $20 billion, and had already invested $8 billion. Anthropic admitted in the same notice that growth had strained its systems and hurt reliability for free, Pro, Max and Team users, mostly at busy hours.
- **Source:** Anthropic and Amazon expand collaboration, https://www.anthropic.com/news/anthropic-amazon-compute. Read in full.
- **Kind:** documented. "Up to" figures are ceilings.
- **Current?** The deal stands; the filing later put the Amazon minimum at $110 billion (D1 sources).
- **Find on page:** "more than $100 billion over the next ten years" ; "impacted reliability and performance"

#### D3. Anthropic spreads its work over Google, Amazon, Nvidia and some AMD chips, with large Google, Broadcom and Microsoft contracts
- **Track:** status: current | by: Anthropic; Motion and Madness | from: anthropic | published: 2026-04-06 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, compute, google, microsoft, nvidia, chips
- **What it says:** Anthropic trains and runs Claude mainly on three families of chips, and says the mix makes its service more resilient. AMD said in July 2026 that Anthropic already used some of its chips too (D6). It agreed to use up to a million of Google's own chips (TPUs) in October 2025, and signed for several gigawatts more with Google and Broadcom from 2027. In November 2025 it promised $30 billion to Microsoft's cloud, while Nvidia and Microsoft promised to invest up to $10 billion and up to $5 billion. The October 2026 filing lists minimums of $114.5 billion to Google and $44.9 billion to Microsoft, and about $161.2 billion in rent on Broadcom equipment.
- **Source:** Google and Broadcom, https://www.anthropic.com/news/google-broadcom-partnership-compute; Google TPUs, https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services; Microsoft and Nvidia, https://www.anthropic.com/news/microsoft-nvidia-anthropic-announce-strategic-partnerships; Motion and Madness, https://www.motionandmadness.com/p/anthropics-s-1-breakdown-debt-revenue. All read in full.
- **Kind:** documented; filing figures reported. The Google minimum was revised upward in later versions.
- **Current?** Yes. Chip detail is in `AI chips and the supply chain.md`.
- **Find on page:** "multiple gigawatts of next-generation TPU capacity" ; "$30 billion of Azure compute capacity"

#### D4. Anthropic rents computers from SpaceX, a rival's parent, for as much as $120.5 billion, but either side can leave on 90 days' notice from early 2027
- **Track:** status: current | by: Cape Fear Advisors, quoting both companies' filings; Anthropic | from: outside | published: 2026-10-31 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, compute, data-centers, xai
- **What it says:** In May 2026 Anthropic took all of SpaceX's Colossus 1 data center, with more than 300 megawatts and over 220,000 Nvidia chips, and raised some Claude limits the same day. The deals grew to as much as $120.5 billion into 2029, or about $3.1 billion a month once everything is delivered. After first periods ending in January and March 2027, either party may leave on 90 days' notice. The owner also controls xAI, which makes the competing Grok models.
- **Source:** Anthropic and SpaceX: One Relationship, Two Records, https://capefearadvisors.substack.com/p/anthropic-and-spacex-one-relationship; Anthropic, https://www.anthropic.com/news/higher-limits-spacex. Both read in full.
- **Kind:** documented, second-hand; the filings themselves could not be opened.
- **Current?** Yes, and the first exit window opens within weeks.
- **Find on page:** "up to $120.5 billion" ; "more than 300 megawatts of new capacity"

#### D5. Lenders will finance the build-out, mostly when a supplier guarantees the debt; whether Anthropic can afford it is disputed
- **Track:** status: disputed | by: Epoch AI (Campbell Hutcheson); Ed Zitron | from: expert | published: 2026-11-03 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, compute, funding, investment | see: C2, D1
- **What it says:** Epoch's guest author studied $34.5 billion of debt for Google chips leased to Anthropic. Broadcom stands behind $30 billion of it; the part with no guarantee pays 8.5% interest, against 5.75% for most of the guaranteed part. He concludes that, at least in the near term, money is unlikely to be the first thing to run short. Zitron, a persistent critic of AI spending, points to computing costs that rose 77% in a quarter (he says "nearly doubled"), hundreds of billions falling due by 2030, and a rating below "investment grade" on one deal. The two do not fully conflict: Epoch shows that lenders say yes with a guarantee, not that revenue will cover the bills.
- **Source:** Will financing bottleneck AI compute?, https://epochai.substack.com/p/will-financing-bottleneck-ai-compute, read in full; Running Dry, https://www.wheresyoured.at/running-dry/, Anthropic sections read.
- **Kind:** opinion resting on documents. The Epoch post dates from August, before the third-quarter figures, and is labelled as its author's view, not Epoch's. The rating Zitron cites is one agency's view of one Broadcom-backed deal, not of Anthropic as a whole.
- **Current?** Yes. The broader argument is in `AI business, funding and the bubble question.md`.
- **Find on page:** "financing is unlikely to be the immediate" ; "compute costs nearly doubled from"

#### D6. Newer deals vary in certainty: AMD's is signed, one $45 billion site was reported paused, and an Nvidia loan was only being discussed
- **Track:** status: current | by: AMD; CNBC; FinanceFeeds, citing Reuters; The Company Chronicle | from: outside | published: 2026-12-18 | checked: 2026-12-28 | shelf: 30d | about: anthropic-company, compute, chips, data-centers
- **What it says:** AMD will supply up to 2 gigawatts of chips, starting in the first half of 2027, and committed to invest up to $5 billion. CNBC's sources described a $45 billion deal for 460 megawatts from Nscale in West Virginia; in December Nscale was reported to have paused work there until it secures money. Anthropic's $50 billion plan with Fluidstack, announced in November 2025, covers Texas and New York. A loan of about $17 billion for Nvidia chips was in talks in December, not signed.
- **Source:** AMD, https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus; CNBC, https://www.cnbc.com/2026/08/26/anthropic-and-nscale-strike-45-billion-cloud-deal-sources-say.html; FinanceFeeds, https://financefeeds.com/anthropic-ant-stock-129-wednesday-record-close-after-share-unlock-bull-148-bear-117/; Fluidstack plan, https://www.anthropic.com/news/anthropic-invests-50-billion-in-american-ai-infrastructure; Company Chronicle, https://thecompanychronicle.com/story/anthropic-record-12-8-percent-2-07-trillion-nasdaq-100-monday-december-18-2026. All read.
- **Kind:** documented for AMD and Fluidstack, reported from unnamed sources for the rest.
- **Current?** Moving fast; check before relying on any one site.
- **Find on page:** "strategic equity investment of up to $5 billion" ; "Nscale has paused work on one in West Virginia"

### E. Size, offices and business moves

#### E1. Anthropic had about 5,300 employees in September 2026 and offices in North America, Europe and Asia-Pacific
- **Track:** status: current | by: Filing Insights, from the listing filing; Anthropic | from: outside | published: 2026-10-27 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, people, business
- **What it says:** Staff grew from about 40 in April 2022 to about 5,300. The head office is in San Francisco. Europe has London, Dublin, Zurich, Paris and Munich, with Milan announced in May 2026. Asia-Pacific has Tokyo (October 2025), Bengaluru (February 2026), Sydney (April), Seoul (June) and Singapore (October), its fifth in the region.
- **Source:** Filing Insights, https://filinginsights.substack.com/p/inside-anthropics-sec-s-1-filing; Series B, https://www.anthropic.com/news/anthropic-raises-series-b-to-build-safe-reliable-ai; Milan, https://www.anthropic.com/news/milan-office-opening, which lists the European offices; Singapore, https://www.anthropic.com/news/singapore-office-opening; Bengaluru, https://www.anthropic.com/news/bengaluru-office-partnerships-across-india; Sydney, https://www.anthropic.com/news/theo-hourmouzis-general-manager-australia-new-zealand; Seoul, https://www.anthropic.com/news/seoul-office-partnerships-korean-ai-ecosystem; Tokyo, https://www.anthropic.com/news/opening-our-tokyo-office. All read, Tokyo by a helper only.
- **Kind:** documented. Milan was announced as "will open", so check that it has.
- **Current?** The staff count is three months old and the company is growing.
- **Find on page:** "5,300 employees" ; "our fifth in the region"

#### E2. The claim that Anthropic leads the business market rests on a survey by one of its own investors
- **Track:** status: history | by: Menlo Ventures | from: outside | published: 2025-12-09 | checked: 2026-12-28 | shelf: never | about: anthropic-company, adoption, business, openai
- **What it says:** Menlo estimated that Anthropic took 40% of what US businesses spent on language models in 2025, against 27% for OpenAI and 21% for Google. It surveyed 495 US decision-makers in November 2025 and combined their answers with its own model of the market. Menlo is an investor in Anthropic, so treat the figure as a hint, not a measurement.
- **Source:** 2025: The State of Generative AI in the Enterprise, https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise. Market-share and method sections read.
- **Kind:** measured, with a conflict of interest. Shares are self-reported use, weighted by the authors; no margin of error is given.
- **Current?** A year old in a fast market. Newer comparisons belong in `Business, law and finance.md`.
- **Find on page:** "Anthropic now earns 40% of enterprise LLM spend"

#### E3. Anthropic pledged in February 2026 that Claude will carry no advertising
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-02-04 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, claude-app, business
- **What it says:** Anthropic says there will be no sponsored links beside chats, and that advertisers will not influence answers. Its reason is that people share private and serious matters, and ads would give Claude a motive other than helping. It adds that if it ever changes its mind it will explain why, so this is a policy, not a binding promise.
- **Source:** Claude is a space to think, https://www.anthropic.com/news/claude-is-a-space-to-think. Read in full.
- **Kind:** documented. Company policy, also used as marketing against OpenAI.
- **Current?** Yes. Morningstar still cited it in November 2026.
- **Find on page:** "Claude will remain ad-free"

#### E4. Anthropic put $100 million behind a plan to train 10,000 engineers at customers and consulting firms by the end of 2027
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-02 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, business, adoption, jobs
- **What it says:** Claude Frontier Academy's first program is for software engineers nominated by their employers. They spend several days in person, pass a graded practical, then lead a real Claude project at their own organization for 12 weeks and are assessed again. The first groups came from Accenture, Bain, Capgemini, Commonwealth Bank of Australia, Deloitte, McKinsey, Morgan Stanley and Novo Nordisk. Anthropic's reason is that people who can make AI work inside a real business are the hardest talent to find.
- **Source:** Anthropic invests $100 million to train 10,000 engineers, https://www.anthropic.com/news/claude-frontier-academy. Read in full.
- **Kind:** documented. The company's announcement. 10,000 is an aim, and the training also spreads use of its own product.
- **Current?** The first people to finish were expected in early 2027, so there are no results yet.
- **Find on page:** "train 10,000 Frontier Deployed Engineers"; "move into the 12-week residency"

### F. The dispute with the Pentagon

#### F1. The Pentagon broke with Anthropic in February 2026 after it refused to drop two limits on military use
- **Track:** status: history | by: Anthropic (Dario Amodei) | from: anthropic | published: 2026-02-26 | checked: 2026-12-28 | shelf: never | about: anthropic-company, government, defense, history | see: F4
- **What it says:** Anthropic had a two-year Defense Department agreement, worth up to $200 million, from July 2025. It would not allow Claude to be used for mass surveillance of Americans or for weapons that choose and fire on targets with no human involved. The Department wanted a contract allowing any lawful use. Amodei refused in public on 26 February. The next day President Trump told agencies to stop using Anthropic, and Defense Secretary Pete Hegseth announced he would label it a "supply chain risk". Anthropic sued on 9 March. Amodei had by then apologized for a leaked staff message about the affair.
- **Source:** Amodei's statement of 26 February, https://www.anthropic.com/news/statement-department-of-war; Anthropic's reply of 27 February, https://www.anthropic.com/news/statement-comments-secretary-war; Where things stand, https://www.anthropic.com/news/where-stand-department-war; Wikipedia's account, https://en.wikipedia.org/wiki/Anthropic%E2%80%93United_States_Department_of_Defense_dispute, for dates. Read.
- **Kind:** documented, mostly by one party. The government's version is in F4.
- **Current?** The background to the court cases below.
- **Find on page:** "these two exceptions have not been a barrier" ; "apologize directly for a post"

#### F2. A San Francisco judge called one designation illegal punishment for speaking out
- **Track:** status: current | by: US District Court, Northern District of California (Judge Rita Lin); CNBC | from: outside | published: 2026-08-27 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, government, defense, law | see: F3
- **What it says:** The Pentagon used two laws, so the fight went to two courts. In March Lin blocked the first designation, finding it was probably retaliation for criticizing the government in the press. On 27 August she ruled it illegal, a breach of the First Amendment, which protects free speech. In the March order she stressed what the case was not about: the Department may stop using Claude and hire someone else whenever it likes. The question was whether it could go further and brand the company a danger.
- **Source:** Order of 26 March 2026, https://storage.courtlistener.com/recap/gov.uscourts.cand.465515/gov.uscourts.cand.465515.134.0.pdf, read in part; CNBC on the August ruling, https://www.cnbc.com/2026/08/28/judge-blocks-pentagon-blacklist--anthropic-.html, read in full.
- **Kind:** documented (court order) and reported.
- **Current?** Yes for this designation. No appeal of the August ruling was found, but the search was limited.
- **Find on page:** "classic illegal First Amendment retaliation" ; "technically remains a supply chain risk"

#### F3. An appeals court in Washington upheld the second designation by 2 to 1, and a rehearing request was undecided at last check
- **Track:** status: current | by: US Court of Appeals for the D.C. Circuit; CNBC | from: outside | published: 2026-09-25 | checked: 2026-12-28 | shelf: 30d | about: anthropic-company, government, defense, law | see: F2
- **What it says:** On 25 September Judges Katsas and Rao found that the Department had good support for treating Claude in its systems as a security risk under the second law. Judge Henderson disagreed about what the law covers. The panel also rejected Anthropic's claim that it was punished for speech, and by the government's account no judge dissented on that point. The panel delayed the effect of its ruling so that Anthropic could ask for a rehearing. Anthropic asked for a rehearing; the court told the government to answer, and it did so on 18 November. The public record seen shows no decision after that. The same court had refused in April to suspend the designation, so it stayed in force for the defense systems it covers.
- **Source:** CNBC, https://www.cnbc.com/2026/09/25/pentagon-anthropic-ai-risk-appeals-court.html, read in full; docket 26-1049, https://www.courtlistener.com/docket/72380208/anthropic-pbc-v-united-states-department-of-war/?order_by=desc, read in part; Wikipedia, https://en.wikipedia.org/wiki/Anthropic%E2%80%93United_States_Department_of_Defense_dispute, for the April refusal; government response of 18 November, https://storage.courtlistener.com/recap/gov.uscourts.cadc.42923/gov.uscourts.cadc.42923.1208909414.0.pdf, for the speech claim.
- **Kind:** documented. The opinion itself was not read, only accounts of it.
- **Current?** The copy of the docket seen was last updated on 18 November, so a ruling since then could have been missed.
- **Find on page:** "The 2-1 decision rejected Anthropic" ; "DISSENTING OPINION"

#### F4. The government says a supplier it cannot trust could build hidden limits into a model; Anthropic says it cannot touch a model once the military has it
- **Track:** status: disputed | by: US Department of Justice; Anthropic, as recorded by Judge Lin | from: outside | published: 2026-11-18 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, government, defense, control | see: F2, F3
- **What it says:** The government's brief says the issue is whether the vendor can be trusted, not free speech. It says Claude refused some government tasks because of built-in limits that the clients had not been told about. Anthropic's evidence in the California case was that a model running on closed military networks is beyond its reach, so it cannot change it or switch it off. Lin noted that the government had not rebutted this. The two points can both be true: limits trained in before delivery do not need access afterwards.
- **Source:** Government response, https://storage.courtlistener.com/recap/gov.uscourts.cadc.42923/gov.uscourts.cadc.42923.1208909414.0.pdf; Lin's order, https://storage.courtlistener.com/recap/gov.uscourts.cand.465515/gov.uscourts.cand.465515.134.0.pdf. Both read in part.
- **Kind:** documented claims by two opponents in court. The last sentence above is this file's reading.
- **Current?** The live argument in the rehearing request.
- **Find on page:** "trustworthiness of the vendor" ; "no ability to access, alter, or shut down"

#### F5. A Pentagon contractor says Claude has been replaced there, while civilian agencies are using it more
- **Track:** status: current | by: The Next Web, quoting Shyam Sankar of Palantir; Anthropic | from: outside | published: 2026-10-27 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, government, defense, adoption
- **What it says:** Palantir's technology chief said on television in October that the Pentagon had already replaced Claude with no effect on operations. Wikipedia also dates the end of the Department's phase-out to October. Two weeks later Anthropic announced a wider deal with the General Services Administration, which buys for the government. It gives federal, state, local and tribal bodies a 40% discount. Anthropic says about 500 US government organizations use Claude and that use in civilian federal agencies grew about twentyfold in a year.
- **Source:** The Next Web, https://thenextweb.com/news/palantir-shyam-sankar-pentagon-replaced-anthropic-face-the-nation; Expanding our partnership with GSA, https://www.anthropic.com/news/expanding-partnership-gsa. Both read in full. Wikipedia, https://en.wikipedia.org/wiki/Anthropic, for the phase-out.
- **Kind:** reported and documented, both by interested parties. Palantir sells to the Pentagon; Anthropic's growth figures have no published base.
- **Current?** Yes. The two statements are about different parts of government.
- **Find on page:** "no operational impact" ; "usage across federal civilian agencies"

#### F6. Two respected writers split on whether a company may set limits on military use at all
- **Track:** status: disputed | by: Dean W. Ball; Ben Thompson (Stratechery) | from: expert | published: 2026-03-02 | checked: 2026-12-28 | shelf: 365d | about: anthropic-company, defense, government, governance | see: F1
- **What it says:** Ball argues that the government could have cancelled the contract, and instead tried to ruin the company, which warns every firm in America to accept the state's terms. Thompson argues that if AI is as powerful as Anthropic says, no government can let a private firm keep the last word on its use. He adds that he does not want Anthropic destroyed. The first argument is about how the state behaved; the second is about who should hold power.
- **Source:** Clawed, https://www.hyperdimensional.co/p/clawed; Anthropic and Alignment, https://stratechery.com/2026/anthropic-and-alignment/. Both read in full.
- **Kind:** opinion.
- **Current?** Written before the rulings, but the positions still frame the debate. More in a file on government and defense that is not written yet.
- **Find on page:** "announced his intention to commit corporate murder" ; "tolerable for the U.S. to allow"

### G. Politics, safety criticism and legal trouble

#### G1. Opponents have accused Anthropic of using fear to get rules that suit it since at least October 2025
- **Track:** status: history | by: TechCrunch (Rebecca Bellan); Anthropic (Dario Amodei) | from: outside | published: 2025-10-21 | checked: 2026-12-28 | shelf: never | about: anthropic-company, us-policy, regulation, china
- **What it says:** David Sacks, then the White House's AI adviser, said Anthropic was scaring people in order to win rules that would block smaller rivals. Amodei replied that it had opposed only one part of the president's 2025 bill, a ten-year ban on state AI laws, which the Senate itself removed by 99 to 1. He said the California safety law it backed, SB 53, exempts companies with revenue under $500 million. He also said Anthropic refuses to sell to companies controlled by China, at a cost to its income.
- **Source:** TechCrunch, https://techcrunch.com/2025/10/21/anthropic-ceo-claps-back-after-trump-officials-accuse-firm-of-ai-fear-mongering/; Amodei's statement, https://www.anthropic.com/news/statement-dario-amodei-american-ai-leadership. Both read in full.
- **Kind:** opinion on both sides. Sacks is also a technology investor.
- **Current?** The accusation is still repeated.
- **Find on page:** "sophisticated regulatory capture strategy" ; "in a 99-1 vote"

#### G2. Anthropic gave $40 million to a pro-regulation group that also spent heavily in the 2026 elections and lost its biggest race
- **Track:** status: current | by: Anthropic; The San Francisco Standard (Emily Shugerman and Dustin Gardiner); Fortune | from: outside | published: 2026-10-31 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, elections, us-policy, regulation
- **What it says:** The two gifts to Public First Action may not be used to elect candidates, Anthropic says. The group also raised money elsewhere, including $1 million from Dario Amodei himself, and spent about $28 million on candidates who favor regulation. It says its non-profit arm spent another $30 million from July on polling and "educational" advertising. Its main race was for Alex Bores, who lost a New York primary for Congress. The Standard puts that spending at $12 million and Fortune at about $15 million, against roughly $8 million from an industry group on the other side.
- **Source:** Anthropic, https://www.anthropic.com/news/donation-public-first-action; The San Francisco Standard, https://sfstandard.com/2026/10/31/losing-donors-fire-ai-industry-super-pac-retreats/; Fortune, https://fortune.com/2026/11/04/candidates-backed-by-ai-super-pacs-result/. Read.
- **Kind:** documented and reported. Money given for one purpose frees other money for another, so the limit on Anthropic's gift means less than it sounds; that is this file's comment.
- **Current?** Final spending totals may differ once all reports are filed.
- **Find on page:** "bringing our total support to $40 million" ; "funded largely by AI company Anthropic"

#### G3. A leaked draft law written by Anthropic was attacked by safety groups as weaker than a bill already in Congress
- **Track:** status: current | by: Transformer (Shakeel Hashim); Anthropic's Anthony Cimino, quoted by Zvi Mowshowitz | from: expert | published: 2026-10-19 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, us-policy, regulation
- **What it says:** Transformer says the draft let outside evaluators approve themselves, made the Commerce Department win a court case before stopping a dangerous model, and overrode many state laws, mostly as the FRONTIER Act would but also stopping states from suspending a dangerous model. It judged the text much weaker than the FRONTIER Act, a bill by two members of Congress, though better on company security. Cimino, who runs Anthropic's federal affairs, answered that overriding state law should be narrow and that the wording would be changed to match. Critics said that did not fix the main problems.
- **Source:** Transformer, https://www.transformernews.ai/p/anthropic-leaked-ai-bill-undermines-safety-first-approach, read in full; Zvi Mowshowitz, https://thezvi.substack.com/p/anthropic-does-not-understand-why, read in part.
- **Kind:** opinion based on a leaked text. The draft itself was not read for this file.
- **Current?** No revised text was found. The state of the bills is in `US AI law, courts and liability.md`.
- **Find on page:** "much weaker than the Obernolte/Trahan FRONTIER Act" ; "I lead our federal affairs team"

#### G4. In February 2026 Anthropic dropped its commitment to pause if safeguards fell behind, and people still disagree on whether that broke a promise
- **Track:** status: disputed | by: Anthropic (Holden Karnofsky); Zvi Mowshowitz; GovAI (Sophie Williams, Jonas Freund) | from: expert | published: 2026-04-01 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, rsp, governance | see: G5
- **What it says:** Version 3 of the company's safety policy, published on 24 February, no longer says it will stop on its own. Karnofsky led the change and argues that one careful company pausing alone does not help. He admits Anthropic is to blame for the impression of a firm promise. Mowshowitz says people relied on it, so trust was damaged even if the change was right. The GovAI researchers first reacted badly, mainly because dropping the pledge makes it likelier that Anthropic releases models with unacceptable risks. They moved to a more positive view, because an honest policy beats one that will not be kept, but warn that Anthropic is grading its own homework.
- **Source:** Karnofsky, https://www.lesswrong.com/posts/HzKuzrKfaDJvQqmjh/responsible-scaling-policy-v3; Mowshowitz, https://thezvi.substack.com/p/anthropic-responsible-scaling-policy; GovAI, https://www.governance.ai/analysis/anthropics-rsp-v3-0-how-it-works-whats-changed-and-some-reflections. The first two read in part.
- **Kind:** opinion. Karnofsky works at Anthropic and is married to its president, Daniela Amodei (OfficeChai, cited in B9).
- **Current?** Yes. The policy text and full debate are in `Anthropic's safety policies and commitments.md`.
- **Find on page:** "I take significant responsibility for this change" ; "Anthropic importantly broke promises" ; "dropped its pause commitment"

#### G5. A former Anthropic researcher swore that it treats its risk limits as movable, and an editor once partly sympathetic now doubts its strategy
- **Track:** status: current | by: Transformer (Shakeel Hashim), quoting Mrinank Sharma | from: expert | published: 2026-12-18 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, rsp, governance, existential-risk | see: A1
- **What it says:** Sharma, who used to work on safety at Anthropic, gave a sworn statement in a lawsuit in which four states ask a court to halt advanced AI development. Anthropic is one of the companies being sued. He wrote that the colleagues he worked with widely believed Anthropic had to win the race, and that he fears this was used to lower its own standards. Hashim, who had been "somewhat sympathetic" to Anthropic's strategy, now asks whether its strategy is simply wrong. He also reports its side: it delayed training its next model by at least six weeks for safety and security work, and Jack Clark says it would stop if going on were too dangerous. Asked whether Anthropic would make any formal commitment about what would make it stop, Clark could not tell him.
- **Source:** Anthropic is starting to look like the bad guy, https://www.transformernews.ai/p/anthropic-is-starting-to-look-like-clark-rsi-amodei-ai-risk, "The big story" and the news digest. Those sections read.
- **Kind:** opinion and testimony. The statement was made for one side of a lawsuit and was not read directly. No reply from Anthropic to it was found.
- **Current?** Yes. The case is covered in `US AI law, courts and liability.md`.
- **Find on page:** "can be used to justify almost anything" ; "Anthropic leadership"

#### G6. Outside critics say Anthropic's leaders now play down the worst risks, and one unnamed insider says its own researchers find them overconfident
- **Track:** status: current | by: Zvi Mowshowitz, quoting TIME and 60 Minutes; Yoshua Bengio (LawZero) | from: expert | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, existential-risk, alignment, people
- **What it says:** TIME made Amodei its Person of the Year. It also reported, from one unnamed person, that a growing number of his alignment researchers (those working on keeping AI's goals in line with ours) think he and Kaplan are too confident. Amodei told 60 Minutes that the chance of AI killing everyone within a decade is much lower than 10%. Yoshua Bengio, a Turing Award winner, has asked safety-minded staff to leave all the leading labs, saying safety work inside them does not slow the race enough.
- **Source:** Dario Amodei Downplays Misalignment, https://thezvi.substack.com/p/dario-amodei-downplays-misalignment, opening sections read; Bengio in Transformer, https://www.transformernews.ai/p/yoshua-bengio-if-you-prioritize-safety-leave-frontier-ai-companies, read in full. The TIME article and the broadcast were not opened.
- **Kind:** opinion and second-hand reporting. How many researchers share the worry is unknown. Bengio co-leads a non-profit lab, and is recruiting for it, with a different approach.
- **Current?** Yes. The wider argument is in `The big-risk debate.md`.
- **Find on page:** "Dissension was rising internally too" ; "it is time for you to leave frontier AI companies"

#### G7. An expert panel ranked Anthropic first of 11 companies on safety in December 2026, with a C
- **Track:** status: current | by: Future of Life Institute, AI Safety Index panel | from: expert | published: 2026-12 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, governance, safety-institutes, rsp
- **What it says:** Anthropic scored 2.20, ahead of Google DeepMind (1.66) and OpenAI (1.58), which both got D+. Its grade fell from C+ in the summer, and the other two fell from C. On "existential safety", meaning plans for keeping much more powerful AI under control, it got a D-, and no company did better. So it leads a group that the panel thinks is doing badly.
- **Source:** AI Safety Index, Winter 2026, https://futureoflife.org/ai-safety-index-winter-2026/. Scorecard, key findings and Anthropic section read.
- **Kind:** opinion turned into grades by a panel of seven, on evidence gathered up to 3 November 2026. The institute campaigns for limits on AI. The grades are judgments, not measurements.
- **Current?** Yes; the next edition is likely in mid-2027. A second rating, by SaferAI, is in `Anthropic's safety policies and commitments.md`.
- **Find on page:** "fell from C+ in the Summer 2026 edition"

#### G8. Since 21 December 2026 Opus 5.6 refuses to help with research on pretraining language models, which set off a boycott call
- **Track:** status: current | by: Anthropic (Sam McCandlish); Nathan Lambert; Ben Thompson; Tom's Guide (Amanda Caswell) | from: anthropic | published: 2026-12-18 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, opus-5.6, recursive-improvement, open-weights, governance
- **What it says:** Anthropic announced on 18 December that its next Opus model would block work on pretraining, the first stage of building a large language model. Opus 5.6 came out three days later with the block. Such requests go to Opus 5.5, with a notice; Anthropic estimates this touches fewer than 0.1% of sessions. Since Fable 5.2 it has also slowed how fast its public models improve at such research. Its own internal research models are exempt. It admits that a June safeguard which quietly weakened some answers was "the wrong choice". Lambert, an open-model researcher, says this concentrates knowledge in one company. Thompson had argued in June that Anthropic's safety reasoning keeps leading to more power for Anthropic. Some users posted cancelled subscriptions under the name "deClaude"; nobody has measured how many.
- **Source:** Expanding our safeguards on AI research, https://www.anthropic.com/news/expanding-safeguards-ai-research; the launch page, https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6, "LLM pretraining research"; Lambert, https://www.interconnects.ai/p/anthropics-guardrails-against-open; Thompson, https://stratechery.com/2026/anthropics-safety-superpower/; Tom's Guide, https://www.tomsguide.com/ai/claude/anthropic-facing-declaude-boycott-over-claude-opus-5-6-limits-and-secret-downgrades-to-older-ai-models. Read; Lambert in part.
- **Kind:** documented for the policy, opinion for the criticism.
- **Current?** In force in Opus 5.6; Sonnet 5.6 does not have the block. The reasoning behind it is in `AI improving AI and pacing the frontier.md`.
- **Find on page:** "we will block research on pretraining" ; "blocks research on pretraining large language models" ; "pull up the ladder on ML knowledge"

#### G9. After refusing Saudi money in 2024, Anthropic decided in 2025 to seek Gulf investment, and state funds from Qatar and Abu Dhabi then joined its rounds
- **Track:** status: current | by: WIRED (Kylie Robison), from a leaked memo; Anthropic | from: outside | published: 2025-07-21 | checked: 2026-12-28 | shelf: 365d | about: anthropic-company, funding, geopolitics, ethics
- **What it says:** Amodei told staff that taking the money would probably enrich dictators and that he was not happy about it, but that staying at the front would be substantially harder without it. He wanted purely financial stakes that give investors no control, and admitted they could still gain "soft power". Qatar's state fund invested in the September 2025 round. MGX, an Abu Dhabi state fund, was one of the leaders of the February 2026 round and invested again in May 2026.
- **Source:** WIRED, https://www.wired.com/story/anthropic-dario-amodei-gulf-state-leaked-memo/; Series F, https://www.anthropic.com/news/anthropic-raises-series-f-at-usd183b-post-money-valuation; Series G, https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation; Series H, https://www.anthropic.com/news/series-h. All read.
- **Kind:** reported from a leaked message, and documented for the two funds. The size of their stakes is not given.
- **Current?** Yes; MGX is on the investor list of the last private round.
- **Find on page:** "purely financial investment from Gulf countries" ; "Qatar Investment Authority" ; "MGX, NTTVC"

#### G10. Anthropic settled with authors for $1.5 billion over pirated books, and Sony and other music publishers sued in August 2026
- **Track:** status: current | by: Ars Technica (Ashley Belanger) | from: outside | published: 2026-08-31 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, copyright, law, data
- **What it says:** Anthropic admitted to pirating more than 7 million books. It settled with authors for $1.5 billion. In August 2026 Sony, EMI and Warner Chappell were among music publishers that sued, saying that sum is too small to discourage a company worth trillions. Their suit names Dario Amodei and Benjamin Mann personally and quotes staff chats. Those are accusations, not findings. Anthropic says the suit recycles claims already before the courts and that training is fair use.
- **Source:** Ars Technica, https://arstechnica.com/tech-policy/2026/08/zlibrary-my-beloved-anthropic-staff-chats-extolling-piracy-cited-in-sony-suit/. Read in full.
- **Kind:** reported from a complaint.
- **Current?** The case is open. The court rulings and the settlement terms are in `Copyright, licensing and training data.md`.
- **Find on page:** "personally used BitTorrent" ; "third lawsuit from the same lawyers"

#### G11. A government order took two Claude models offline for everyone in June 2026, and the listing filing names more legal risks
- **Track:** status: current | by: Anthropic; Filing Insights, from the listing filing | from: anthropic | published: 2026-06-12 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, export-controls, regulation, law
- **What it says:** On 12 June the US government ordered Anthropic to cut off all foreign nationals from Fable 5 and Mythos 5. Anthropic could not separate users that way, so it switched both off for all customers. It said the order rested on a narrow way around the model's safeguards and was a mistake. The October filing also lists an inquiry by the Federal Trade Commission, the federal consumer and competition agency.
- **Source:** Statement on the directive, https://www.anthropic.com/news/fable-mythos-access; Filing Insights, https://filinginsights.substack.com/p/inside-anthropics-sec-s-1-filing. Both read in full.
- **Kind:** documented, by one side. The government's reasons were not published in the sources read.
- **Current?** Access came back after 18 days; see `Claude model history.md`. The lesson for users stands: a model can vanish overnight.
- **Find on page:** "abruptly disable Fable 5 and Mythos 5" ; "The FTC has opened an inquiry"

## Not covered

- **The filings themselves.** The US regulator's site refused to load the listing documents, and the Trust's agreement could not be read. Everything about shares, votes and commitments comes from people who quoted them.
- **Anything found only by searching late in the work.** The search allowance ran out before the final checks, so new events were followed only through known pages. A court ruling after 18 November, a newly filled board or Trust seat, or news on the West Virginia site could be missing.
- **OpenAI's side of the 2020 split,** and any independent account of it.
- **Anthropic's answers** to Sharma's statement and to Hashim's article. None was found.
- **Results for the last quarter of 2026,** which were not out.
- **Smaller programmes,** such as the Anthropic Institute (Jack Clark's in-house group studying AI's effects on society), Claude Corps, the Gates Foundation partnership, the Fellows programme, other partner training, the purchase of Stainless, and the services company set up with Blackstone and Goldman Sachs. They were read and left out as minor for this file.
- **Models, safety rules, copyright rulings and AI law in detail,** which have their own files, named above.
