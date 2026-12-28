# Copyright, licensing and training data

Covers whether AI companies may train on other people's work without asking, what courts have said, the Anthropic settlement, what models remember of their training text, licences and crawler blocking, who owns what AI produces, and which AI companies will defend you if it infringes. Music companies' suits against Suno and Udio, and their licensing deals, are in `Speech, voice and music.md` (group F). What is in training sets and how it is filtered is in `Pretraining, data and scaling laws.md` (group C). The EU AI Act in general is in `EU and worldwide AI rules.md`; other US lawsuits are in `US AI law, courts and liability.md`. Anthropic is a defendant in several cases below and also made the model that wrote this file.

## In short

As of 2026-12-28.

- **No US appeals court has decided whether training a chatbot on copyrighted text is legal.** Two California trial judges sided with AI companies in 2025, for different reasons, and neither ruling binds other courts (A1, A3). The first appeals ruling, in September 2026, went against an AI company, but its tool only returned existing passages, and the court set chatbots aside (A4).
- **How the copies were obtained is a separate question, and it has cost the most so far.** The judge who approved training on books also held that Anthropic's library of pirated books was not excused (A2). That led to a $1.5 billion settlement, now being paid. It settles past copying only. It does not cover what Claude outputs, or anything from 25 August 2025 on (C1, C2). Book authors now make a similar piracy argument against OpenAI (B2).
- **The live argument is about harm to the market.** Two questions split the courts. Does a flood of competing AI work count as harm (A3, E3)? Does a lost chance to sell training licences count (A5)? The US Justice Department sides with AI companies on training; the Copyright Office's 2025 report expected some training to be fair and some not, and took the flood argument seriously (A6, A7). Paid licences do exist, mostly for big publishers. Reported prices run from a few million to about $60 million a year (F1).
- **Rulings that could change this file may come soon.** Fair use motions have been argued in the lyrics case against Anthropic (B3) and the authors' case against Databricks (B5). In the New York cases against OpenAI, the Authors Guild expects a hearing in early 2027 (B1). No ruling was found in any of them. The picture and film cases are further off: no US fair use ruling was found over Midjourney or Stable Diffusion, and the artists' main hearing is set for November 2027 (B8, B9). A judge let the studios' claims against the makers of the Hailuo video service go ahead in May 2026, which proves nothing yet (B11).
- **Models can hold long stretches of some books.** Researchers got almost all of one Harry Potter book out of a jailbroken 2025 Claude model, but most attempts yielded little, even though they mostly chose books already known to be memorized. No retest on current models was found (D2, D3).
- **Views abroad differ too.** A Munich court says a memorized song inside a model is itself a copy; an adviser to the EU's top court calls that inference far-fetched, in an opinion that binds nobody (H1, H2). A Delhi judge found training probably allowed, in an early-stage order (H7). Japan and Singapore have exceptions that their governments say cover most AI training, with limits (H11, H14).
- **In the US, the Copyright Office says prompting alone does not make you the author.** A court case is testing that (G3). Your own writing, selection and editing can be protected (G1), but to register it you must say which parts AI made and leave them out (G4). Anthropic's and OpenAI's terms hand you their rights in the output, but that cannot create a copyright the law does not give (G2, G10).
- **If someone sues you over AI output, whether the AI company defends you depends on your plan.** Anthropic, OpenAI, Google and Microsoft promise this to certain paying business customers, each with exclusions. No such promise was found in the consumer terms read for OpenAI, Google and Microsoft, or in Midjourney's (G2, G10 to G13).
- **Open-source licences and AI-written code are unsettled.** No court ruling was found on whether AI can rewrite code to escape its licence, or on who owns code an AI wrote (G5, G7). OpenAI itself warns that generated code may carry someone else's licence (G6). Check a project's AI policy before you contribute (G8, G9).
- **What to do.** If you want to own something made with AI, put real human expression into it and keep drafts and prompts that show it (G1, H9). If you publish online, name the training crawlers in robots.txt, but treat it as a request: many bots ignore it, though ClaudeBot and GPTBot made notable efforts to comply in one 2025 study (F4, F5). If your business relies on AI output, check that your plan includes legal protection and read the exclusions: Anthropic's does not cover a claim that arises from your own edits, OpenAI's excludes output that was modified, and Google's covers only unmodified output (G2, G10, G11). Do not repeat "training is legal" or "training is theft" as settled law. This is a summary, not legal advice.

## Where sources disagree

**Does competition from AI work count against fair use?** Judge Chhabria says a flood of AI books could sink a fair use defence (A3), and the Copyright Office's 2025 report also counts such dilution as harm (A6). Judge Alsup, the Justice Department and Wayne Brough of R Street say ordinary competition is not a copyright harm (A1, A7, E3). Christopher Yoo takes a middle line: harm counts only when it comes from protected expression or a market the law reserves to the owner (E3). A ruling in the lyrics or OpenAI cases, then an appeal, would settle it.

**Is there a right to be paid for training licences?** Both 2025 California rulings said no. The Third Circuit counted the lost licence market as harm (A5). Authors Alliance calls that reasoning circular (E4). The spread of real licences (F1) makes the owners' side easier to argue. An appeals ruling on a chatbot would settle it for that region, and the Supreme Court for the country.

**Is a work stored inside a model?** The Munich court says yes, if the model can reproduce it (H2). The EU court's adviser says an infringing output does not prove a stored copy (H1). In England the point was not tested, because Getty accepted that the image model held no copies (H4). The science supports neither side fully: a few books are held almost whole, most are not (D2). The Munich appeals may settle it for Germany.

**Does fine-tuning unlock whole books?** Xinyue Liu, Jane Ginsburg, Tuhin Chakrabarty and colleagues report up to 85-90% recall. A. Feder Cooper says their measure counts matches too short to show that (D4). A rerun with negative controls and longer matches would settle it.

**Can prompting alone make you an author?** The US Copyright Office says no, with today's tools (G1). Jason Allen says his 624 prompts did, and a Colorado court has yet to rule (G3). Guidance in Japan and South Korea leaves room for detailed, creative prompting (H11, H13), and Chinese courts have protected images whose makers revised prompts and settings (H9). None of them protects the result of one simple prompt.

**Should open-source projects take AI-written code?** GCC declines sizeable pieces for now (G9). The Linux kernel accepts AI help if a human reviews it and vouches for it (`Coding agents and how software is made now.md`, H4). The Software Freedom Conservancy backs projects that refuse, but thinks contributors who use AI should be welcomed, with full disclosure (G8). A ruling on who owns such code, and what licence it carries, would remove one of the doubts.

## Findings

### A. The legal test and the main US rulings

#### A1. A US judge held that training Claude on books was fair use, in a case where no copied output was alleged
- **Track:** status: disputed | by: US District Court, Northern District of California (Judge William Alsup) | from: outside | published: 2025-06-23 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, anthropic-company | see: A3
- **What it says:** Fair use is the US rule that allows some copying without permission. Judges weigh four things: the purpose of the use, the kind of work, how much was taken, and the effect on the work's market. In Bartz v. Anthropic the judge called training on the authors' books "exceedingly transformative", meaning it served a very different purpose. He compared fear of competing books to complaining that schoolchildren are taught to write. He stressed that the authors did not claim any output copied them, and said that would be a different case.
- **Source:** Order on Fair Use, Bartz v. Anthropic, https://storage.courtlistener.com/recap/gov.uscourts.cand.434709/gov.uscourts.cand.434709.231.0.pdf. Read in part.
- **Kind:** documented. One trial judge's ruling, never reviewed on appeal because the case settled.
- **Current?** It stands but binds no other court. Another judge in the same district rejected its view of market harm two days later (A3).
- **Find on page:** "was exceedingly transformative and was a fair"

#### A2. The same ruling said a later training use does not excuse building a library of pirated books
- **Track:** status: current | by: US District Court, Northern District of California (Judge William Alsup) | from: outside | published: 2025-06-23 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, data, anthropic-company
- **What it says:** Anthropic downloaded over seven million pirated copies of books and kept them as a permanent library, even after deciding not to train on some. That was not fair use. Buying print books, scanning them and discarding the paper was fair, because each scan replaced a copy it owned. The claim over the pirated library was headed for trial when the case settled (C1).
- **Source:** Order on Fair Use, Bartz v. Anthropic, https://storage.courtlistener.com/recap/gov.uscourts.cand.434709/gov.uscourts.cand.434709.231.0.pdf, "The Pirated Library Copies". Read in part.
- **Kind:** documented. Trial-court ruling.
- **Current?** Not appealed. Courts are not uniform: in A3 the use of pirate-library copies did not stop Meta winning on training.
- **Find on page:** "had no entitlement to use pirated copies"

#### A3. Meta won on training because the authors brought no evidence of a flooded market, and the judge said most such training is probably illegal
- **Track:** status: disputed | by: US District Court, Northern District of California (Judge Vince Chhabria) | from: outside | published: 2025-06-25 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, meta | see: A1
- **What it says:** In Kadrey v. Meta the judge agreed that training was highly transformative. But he wrote that a model able to turn out endless competing works can badly harm the market for the originals ("market dilution"), and that in most cases this will likely make unlicensed training illegal. The thirteen authors barely raised the point and offered no evidence of it, so Meta won. He said the ruling covers only them and does not show Meta's training was lawful.
- **Source:** Order on cross-motions for partial summary judgment, Kadrey v. Meta, https://storage.courtlistener.com/recap/gov.uscourts.cand.415175/gov.uscourts.cand.415175.598.0.pdf, introduction. Read in part.
- **Kind:** documented. Trial-court ruling. The dilution theory is the judge's reasoning, not a finding that it happened.
- **Current?** The theory is disputed (A1, A7, E3). A claim over Meta sharing files while torrenting was left open; new motions in the case were filed in December 2026.
- **Find on page:** "these plaintiffs made the wrong"

#### A4. The first US appeals ruling on AI training went against the AI company, for a tool that did not generate text
- **Track:** status: current | by: US Court of Appeals for the Third Circuit; Fox Rothschild (Melissa E. Scott) on the rehearing | from: outside | published: 2026-09-29 | checked: 2026-12-28 | shelf: 120d | about: copyright, law
- **What it says:** Ross Intelligence used Westlaw's headnotes (short summaries of legal points) to train a rival legal search tool. In Thomson Reuters v. Ross the court held that 2,243 headnotes are protected and the use was not fair. Both products had the same purpose, so the use was "minimally transformative, at best". Only the nature of the work slightly favoured Ross. The court noted that Ross at times acted in bad faith. A footnote sets the case apart from Bartz and the OpenAI litigation, because Ross's tool could not generate original expression.
- **Source:** Opinion, No. 25-2153, https://www2.ca3.uscourts.gov/opinarch/252153p.pdf. Read in part; Rehearing Denied, https://www.legal500.com/intelligence/united-states/intellectual-property/rehearing-denied-the-third-circuits-landmark-ai-fair-use-ruling-in-thomson-reuters-v-ross-stands-is-the-supreme-court-next. Read in part.
- **Kind:** documented. The court's own opinion, plus a law firm on what followed.
- **Current?** Binding in the Third Circuit (Pennsylvania, New Jersey, Delaware and the US Virgin Islands). Rehearing was denied on 2 December 2026. Ross's lawyer has said it will ask the Supreme Court to hear the case.
- **Find on page:** "minimally transformative, at best"; "denied Ross’s petition for panel rehearing"

#### A5. Courts have split on whether losing the chance to sell training licences counts as harm
- **Track:** status: disputed | by: US District Court, Northern District of California (Judges Alsup and Chhabria); US Court of Appeals for the Third Circuit | from: outside | published: 2026-09-29 | checked: 2026-12-28 | shelf: 120d | about: copyright, law, business | see: E4
- **What it says:** The two California judges disagreed on market dilution but agreed here: authors have no legal right to a market for training licences. Judge Chhabria called the argument a clear loser. The Third Circuit went the other way in Ross. It said a market for licensing headnotes as AI training text was rapidly developing, and that Ross harmed it, even though Thomson Reuters had never licensed them to others.
- **Source:** Kadrey order, https://storage.courtlistener.com/recap/gov.uscourts.cand.415175/gov.uscourts.cand.415175.598.0.pdf; Ross opinion, https://www2.ca3.uscourts.gov/opinarch/252153p.pdf; Bartz order (A1). Relevant parts read.
- **Kind:** documented. Three rulings; setting them side by side is this library's work.
- **Current?** The appeals ruling carries more weight but binds only its own region, and concerned a non-generative rival product.
- **Find on page:** "both of these arguments are clear losers"; "did not license its headnotes to others"

#### A6. The US Copyright Office expects some training to be fair use and some not
- **Track:** status: disputed | by: US Copyright Office | from: outside | published: 2025-05-09 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, us-policy, data | see: A7
- **What it says:** The Office puts uses on a scale. Noncommercial research whose outputs cannot reproduce the works is likely fair. Copying expressive works from pirate sources to make competing content, when licences are reasonably available, is unlikely to be. Much falls between. The Office also said, while calling it uncharted territory, that a flood of AI works in the same genre can count as market harm. It recommended letting licensing markets develop without government action for now.
- **Source:** Copyright and Artificial Intelligence, Part 3: Generative AI Training (pre-publication version), https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-3-Generative-AI-Training-Report-Pre-Publication-Version.pdf, Conclusion and the section on market dilution. Read in part.
- **Kind:** opinion. An agency's analysis; courts need not follow it.
- **Current?** Still listed as pre-publication in December 2026. The Justice Department now argues a broader view (A7).
- **Find on page:** "will qualify as fair use, and some will not"

#### A7. The Trump administration says training is fair use and has told the court in the OpenAI cases so
- **Track:** status: disputed | by: US Department of Justice; The White House | from: outside | published: 2026-09-01 | checked: 2026-12-28 | shelf: 120d | about: copyright, law, us-policy, openai | see: A3, A6
- **What it says:** In a filing on 1 September 2026 the department argued that training on text is transformative and that the market-effect factor "heavily favors fair use". It called the dilution passage in Kadrey a misreading of the law. It said outputs that copy can be judged case by case. In March the White House had said training does not violate copyright, while leaving the question to the courts. It suggested Congress consider letting rights holders bargain as a group without antitrust risk.
- **Source:** Statement of Interest of the United States, In re OpenAI, https://www.musicbusinessworldwide.com/files/2026/09/gov.uscourts.nysd_.640396.1682.0.pdf (court-stamped copy on a trade news site). Read in part; National Policy Framework for AI, Legislative Recommendations, https://www.whitehouse.gov/wp-content/uploads/2026/03/03.20.26-National-Policy-Framework-for-Artificial-Intelligence-Legislative-Recommendations.pdf, section III. Read in part.
- **Kind:** opinion. The government's argument, not law.
- **Current?** The New York court has not ruled. The Third Circuit said the filing's concerns did not apply to Ross.
- **Find on page:** "the fourth factor heavily favors fair use"; "it acknowledges arguments to the contrary"

### B. Cases still open

#### B1. There is still no fair use ruling in New York Times v. OpenAI, and one could come in 2027
- **Track:** status: current | by: Authors Guild; Haynes Boone (Gregory Huh); AI Vortex | from: outside | published: 2026-11-24 | checked: 2026-12-28 | shelf: 30d | about: copyright, law, openai, microsoft, rag
- **What it says:** The Times case, filed in December 2023, is joined with other news and author suits before Judge Sidney Stein. Both sides have asked him to rule without a trial, and briefs on the first round were finished on 20 November 2026. The Authors Guild expects a hearing in early 2027 and possibly a decision in spring. On 25 November the news plaintiffs filed a further motion aimed at ChatGPT's answers and at copying articles at question time (retrieval). Microsoft says 8.2 million chat logs show Copilot virtually never displays even a sentence of news.
- **Source:** Authors Guild v. OpenAI: Latest News, https://authorsguild.org/advocacy/artificial-intelligence/authors-guild-v-openai/. Read in part; Second Circuit Revives Copyright Claims Against OpenAI, https://www.haynesboone.com/news/alerts/second-circuit-revives-copyright-claims-against-openai, closing section; NYT v. OpenAI, https://www.aivortex.io/legal/ai-case-law/nyt-v-openai/. Read in part.
- **Kind:** reported. The Guild is a plaintiff, and its timing is a guess. Microsoft's figure is its own claim.
- **Current?** No ruling found by 28 December 2026.
- **Find on page:** "will likely take place in early 2027"; "moved for summary judgment that OpenAI infringed"; "8.2 million chat logs"

#### B2. Book authors say OpenAI trained early GPT models on pirated books and hid it
- **Track:** status: current | by: Authors Guild; TorrentFreak | from: outside | published: 2026-09-07 | checked: 2026-12-28 | shelf: 120d | about: copyright, law, data, openai, microsoft, anthropic-company
- **What it says:** The authors' motion says OpenAI took books from the pirate site LibGen, called the sets "Books1" and "Books2" in the GPT-3 paper, and deleted the files in 2022 over legal concerns. The Guild says it is undisputed that OpenAI downloaded millions of pirated books and trained on many. It quotes Dario Amodei, then at OpenAI and now Anthropic's chief executive, calling LibGen "a bit sketchier" as a source. OpenAI says the purpose was training and that this is fair use.
- **Source:** OpenAI's ChatGPT Was Built on Concealed 'Mass Piracy', Authors Tell Court, https://torrentfreak.com/openais-chatgpt-was-built-on-concealed-mass-piracy-authors-tell-court/. Read in part; Unsealed Briefs, https://authorsguild.org/news/ag-v-openai-top-execs-knew-mass-book-piracy-was-illegal/. Read in part; Final Briefs, https://authorsguild.org/news/final-briefs-in-authors-guild-v-openai/. Read in part.
- **Kind:** reported. Mostly one side's account of its own case. Quotations were chosen by the plaintiffs and parts of the filings are sealed.
- **Current?** Undecided. It asks the same question that cost Anthropic $1.5 billion (A2, C1), before a different judge.
- **Find on page:** "deleted its LibGen files in the summer of 2022"; "a bit sketchier"

#### B3. The first lyrics case against Anthropic was argued in October and awaits a ruling
- **Track:** status: current | by: The AI Musicpreneur (Christopher Wieduwilt) | from: outside | published: 2026-10-22 | checked: 2026-12-28 | shelf: 30d | about: copyright, law, anthropic-company, music
- **What it says:** On 21 October 2026 Judge Eumi Lee heard Concord v. Anthropic, over the lyrics to 499 songs. Unlike in Bartz, the publishers say Claude actually reproduced their words. They also cite almost 120,000 requests for new lyrics over six months as competing work. Anthropic says training is fair use, that users are the ones "pushing the button", and that nothing in the record shows harm to the music business. The judge aimed much of her questioning at market harm. The parties did not get through every motion that day.
- **Source:** Concord v. Anthropic hearing, https://www.aimusicpreneur.com/ai-music-news/concord-anthropic-fair-use-summary-judgment-hearing-october-2026/. Read in full.
- **Kind:** reported. A music newsletter drawing on press accounts of the hearing. Each side's claims are its own.
- **Current?** No ruling found by 28 December 2026.
- **Find on page:** "nothing in the record shows harm"

#### B4. At least four more music publisher suits target Anthropic, and two of them name its chief executive
- **Track:** status: current | by: Music Business Worldwide (Murray Stassen); PPC Land (Luis Rijo) | from: outside | published: 2026-12-09 | checked: 2026-12-28 | shelf: 30d | about: copyright, law, anthropic-company, music
- **What it says:** Universal's publishing arm, Concord and ABKCO sued in January 2026 over 20,517 works allegedly used in training and 714 allegedly torrented. In November the judge dismissed the claim that Dario Amodei himself infringed, with permission to try again; a separate claim that he contributed to infringement was not part of that motion. She noted that the publishers had not alleged one example of Claude reproducing any of the 20,517 works. A new complaint on 4 December alleges he took part in torrenting and adds example outputs. Sony and Warner Chappell sued in August, also naming Amodei. BMG and Wise Music (18 December, 2,764 songs) have separate suits.
- **Source:** UMPG, Concord, and ABKCO file third amended complaint, https://www.musicbusinessworldwide.com/umpg-concord-and-abkco-file-third-amended-complaint-in-3b-lawsuit-against-anthropic-and-its-ceo/. Read in full; Wise Music sues Anthropic and Suno, https://ppc.land/wise-music-sues-anthropic-and-suno-seeking-up-to-875m-for-songs/. Read in part.
- **Kind:** reported. Trade press on unproven allegations.
- **Current?** Anthropic and Amodei must answer the January suit's new complaint by 11 January 2027; a hearing on dismissal is set for 31 March or later.
- **Find on page:** "714 works allegedly torrented"; "2,764"

#### B5. The suits are multiplying: about 183 in the US by late December, more than half filed in 2026
- **Track:** status: current | by: ChatGPT Is Eating the World (litigation tracker); Press Gazette | from: outside | published: 2026-12-17 | checked: 2026-12-28 | shelf: 30d | about: copyright, law, anthropic-company, openai, xai
- **What it says:** The tracker counted 175 US copyright suits against AI companies on 17 December, 99 of them from 2026, and 178 a few days later. Five more by over 280 book authors against Elon Musk's AI company (SpaceX Super Intelligence) then bring it to about 183, by this library's addition. One case is near a decision. After an 18 December hearing, Judge Charles Breyer said he expected to rule before Christmas on fair use in authors' claims against Databricks and MosaicML. In October 2026 Canadian publishers became the first news publishers to sue Anthropic that Press Gazette has tracked. Reddit's suit over scraping, based on contract and unfair competition and not copyright, was mostly allowed to proceed in September.
- **Source:** Copyright suits hit 175, https://chatgptiseatingtheworld.com/2026/12/17/copyright-suits-hit-175-v-ai-cos-as-the-post-courier-sues-microsoft-openai/. Read in full; tracker's front page, https://chatgptiseatingtheworld.com, and Mosaic page, https://chatgptiseatingtheworld.com/category/in-re-mosaic-llm-litigation/. Summaries read; Who's suing AI and who's signing, https://pressgazette.co.uk/platforms/news-publisher-ai-deals-lawsuits-openai-google/. Relevant entries read.
- **Kind:** reported. One unofficial count; others may group cases differently.
- **Current?** Changing weekly. No ruling from Judge Breyer was found by 28 December 2026.
- **Find on page:** "the 175th copyright lawsuit"; "expects a decision on summary judgment"; "Coalition of Canadian news publishers vs Anthropic"

#### B6. Programmers cannot sue under one US law just because an AI coding tool leaves out their credit lines
- **Track:** status: current | by: US Court of Appeals for the Ninth Circuit | from: outside | published: 2026-09-16 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, coding-agents, microsoft
- **What it says:** A US law bans removing author and licence information from a work. In Doe v. GitHub the court held that Copilot, as the programmers themselves described it, writes new works that never held that information, so nothing was removed. It did not decide whether Copilot's output infringes copyright. It did not consider a claim about removal during training, because the plaintiffs had given that up. Claims for breaking open-source licences continue.
- **Source:** Opinion, No. 24-7700, https://cdn.ca9.uscourts.gov/datastore/opinions/2026/09/16/24-7700.pdf. Read in part; Haynes Boone alert, https://www.haynesboone.com/news/alerts/ai-legal-news-ninth-circuit-rejects-dmca-section-1202(b)-theory. Read in part.
- **Kind:** documented. Appeals court opinion.
- **Current?** Binding in the Ninth Circuit, which includes California. The training-stage claim is alive in New York (B7).
- **Find on page:** "create new works that never contained that information"

#### B7. Two news sites may sue OpenAI for stripping author information during training, a divided appeals court held
- **Track:** status: current | by: US Court of Appeals for the Second Circuit; Haynes Boone (Gregory Huh) | from: outside | published: 2026-12-04 | checked: 2026-12-28 | shelf: 120d | about: copyright, law, openai, data
- **What it says:** Raw Story and AlterNet say OpenAI removed bylines and copyright notices when it extracted text from their articles. A lower court had thrown the case out. The appeals court revived it, 2 to 1, because the alleged removal method itself made new copies of the articles. It left open whether removing the information is enough of an injury by itself. This decides only that they may sue, not that OpenAI broke the law.
- **Source:** Opinion, No. 25-1756, https://cases.justia.com/federal/appellate-courts/ca2/25-1756/25-1756-2026-12-04.pdf. Read in part; Second Circuit Revives Copyright Claims Against OpenAI, https://www.haynesboone.com/news/alerts/second-circuit-revives-copyright-claims-against-openai. Read in full.
- **Kind:** documented. Appeals court opinion, with a law firm's explanation.
- **Current?** Back before Judge Stein in New York (B1).
- **Find on page:** "persuaded by Appellants’ second theory of standing"; "A divided Second Circuit panel"

#### B8. No court has ruled on the merits of the film studios' case against Midjourney
- **Track:** status: current | by: US District Court, Central District of California (docket on CourtListener); DataPacts | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: copyright, law, images, video
- **What it says:** Disney and Universal sued Midjourney, an image and video generator, in June 2025. Warner Bros. sued in September, and the two cases were joined. The studios say it copied their films and characters to train and returns those characters to users. Midjourney denies infringing, and fair use is the first of its defences. On 23 November 2026 the judge heard its motion to throw out one claim, contributory infringement (helping users to infringe), and has yet to decide it. The claims that Midjourney itself infringed are not part of that motion. Much of the recent docket is argument over evidence.
- **Source:** Docket, Disney Enterprises v. Midjourney, No. 2:25-cv-05275, https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/?order_by=desc. Newest page of entries read; status page, https://datapacts.com/cases/disney-midjourney. Read in part.
- **Kind:** documented for the docket. The claims and defences come from a commercial tracker, last checked by its authors on 16 November 2026.
- **Current?** Pending, with the docket last updated on 23 December 2026. No trial date is set. Evidence gathering was due to run to April 2027, and Midjourney filed a request to change the deadlines on 15 December.
- **Find on page:** "The Court takes the Motion UNDER SUBMISSION"; "no court has ruled on the merits or on fair use"

#### B9. The artists' case over Stable Diffusion and Midjourney will not reach its main hearing until November 2027
- **Track:** status: current | by: US District Court, Northern District of California (Judge William Orrick), docket on CourtListener; AI Litigation Tracker | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: copyright, law, images, diffusion
- **What it says:** In Andersen v. Stability AI, filed in January 2023, artists say image models from Stability AI, Midjourney, DeviantArt and Runway were trained on their work without permission. In August 2024 the judge let the main copyright and trademark-based claims go ahead, and dismissed claims about removed credit lines. On 1 December 2026 he moved the hearing on fair use and similar questions (summary judgment), and on whether the artists can sue as a class, to 10 November 2027.
- **Source:** Docket, Andersen v. Stability AI, No. 3:23-cv-00201, https://www.courtlistener.com/docket/66732129/andersen-v-stability-ai-ltd/?order_by=desc. Recent entries read; case summary, https://ailitigationtracker.org/cases/andersen-v-stability/. Read in full.
- **Kind:** documented for the date. The 2024 ruling is taken from the tracker.
- **Current?** The date has moved several times and may move again. Pages that give February or September 2027 are out of date.
- **Find on page:** "Motion for Summary Judgment set for 11/10/2027"; "core copyright and trademark-based claims proceed"

#### B10. Getty's US case against Stability AI goes on, with its watermark claims intact and its copyright claim untested
- **Track:** status: current | by: US District Court, Northern District of California (Judge Trina Thompson); AInvasion on the pause | from: outside | published: 2026-04-23 | checked: 2026-12-28 | shelf: 30d | about: copyright, law, images
- **What it says:** Getty dropped its Delaware suit and filed again in California in August 2025. It says Stability's models trained on its photos and sometimes output garbled copies of its watermark. In April 2026 the judge let the trademark and unfair competition claims go ahead. She dismissed one claim, over false copyright information, because Getty had not alleged that Stability meant to aid infringement, and gave it a chance to try again. Stability had not asked her to dismiss the copyright claim, so the order says nothing on whether training was legal.
- **Source:** Order on motion to dismiss, Getty Images v. Stability AI, No. 3:25-cv-06891, https://chatgptiseatingtheworld.com/wp-content/uploads/2026/04/Judge-Thompson-order-re-MTD-in-Getty-Images-v.-Stability-AI-April-23-2026.pdf (copy on a tracker site). Read in full; AI training data lawsuits, https://www.ainvasion.com/ai-training-data-lawsuits. Getty entry read.
- **Kind:** documented for the order. The pause is second-hand: the docket could not be read.
- **Current?** Reported as paused until 13 January 2027, so check after that. Getty's UK case, which it lost on appeal, is H4.
- **Find on page:** "GRANTS IN PART and DENIES IN PART"; "stayed until 13 Jan 2027"

#### B11. A US judge let the studios' case over AI videos of their characters go ahead against the makers of Hailuo
- **Track:** status: current | by: US District Court, Central District of California (Judge Stanley Blumenfeld), as reported by VitalLaw (Matthew Hersh); DataPacts | from: outside | published: 2026-05-27 | checked: 2026-12-28 | shelf: 120d | about: copyright, law, video, images, chinese-labs
- **What it says:** On 22 May 2026, in Disney v. MiniMax, the judge refused to dismiss claims against two MiniMax companies behind the Chinese video service Hailuo. He found it plausible that they copied the studios' characters twice, in training and again in outputs. He also found it plausible that they encouraged users to infringe, since the complaint says they advertised with videos of those characters. Outputs prompted by the studios' own lawyers still counted at this stage. Nothing has been proved: the judge had to assume the complaint was true.
- **Source:** Disney's contributory infringement claim against AI company Hailuo survives, https://www.vitallaw.com/news/copyright-c-d-cal-disney-s-contributory-infringement-claim-against-ai-company-hailuo-survives-a-cox-v-sony-challenge/ipm01d360cd19ce494d2197f4a82991c2f10c. Read in full; status page, https://datapacts.com/cases/disney-minimax. Read in part.
- **Kind:** reported. A legal publisher's account of case No. 2:25-cv-08768 and a commercial tracker; the order was not read.
- **Current?** The companies have since pleaded fair use and other defences. Filings give a trial date of 12 July 2027, but in November both sides asked for a delay of up to six and a half months. No decision on that was found.
- **Find on page:** "readily produces infringing images when prompted"; "is not inclined to delay this case indefinitely"

### C. The Anthropic settlement and Anthropic's position

#### C1. The $1.5 billion settlement covers past copying of listed books, not Claude's outputs or later conduct
- **Track:** status: current | by: US District Court, Northern District of California (Judge Araceli Martínez-Olguín) | from: outside | published: 2026-07-20 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, anthropic-company, data
- **What it says:** The court gave final approval on 20 July 2026. It works out at about $3,000 for each of 482,460 listed books before fees and costs, four times the legal minimum for ordinary infringement. Authors keep any claims about what models output and about conduct from 25 August 2025 on. Anthropic must destroy the files it took from Library Genesis and Pirate Library Mirror, subject to legal holds. It told the court that neither set was in the training data of any model it has released commercially. The judge awarded lawyers $101.6 million, about 6.8% of the fund.
- **Source:** Order Granting Final Approval, Dkt. 680, https://chatgptiseatingtheworld.com/wp-content/uploads/2026/07/Final-Approval-of-Bartz-v.-Antrhopic-Class-Action-Settlement-July-20-2026.pdf (copy on a tracker site). Read in part.
- **Kind:** documented. The training-data statement is Anthropic's own, not a court finding. It names those two sets only; the 2025 ruling also describes Books3, another pirated set.
- **Current?** Being paid out (C2). It set no rule on whether training is legal.
- **Find on page:** "commercially released large language models"; "for a total of 440,490 works"

#### C2. By late December, 93% of the listed books had been claimed and most of the money per book was going out
- **Track:** status: current | by: CASRAI (Gabriel Nieves Castro), from court filings and the Authors Guild | from: outside | published: 2026-12-24 | checked: 2026-12-28 | shelf: 30d | about: copyright, law, anthropic-company
- **What it says:** Claims covered 449,549 of 482,460 books. The claims deadline passed on 30 March. The first payment was $2,203.56 per book, about 70% of the total, with the rest due after Anthropic's last payment into the fund. Two rounds had gone out and a third was due by year end. Books whose claimants disagree wait until the split is settled.
- **Source:** Claims cover 93% of books, https://casrai.org/news/anthropic-authors-settlement-claims-93-percent-costs-motion-2026. Read in full.
- **Kind:** reported. A second-hand summary of court filings.
- **Current?** A hearing on administration costs is set for 28 January 2027. The court's own April figure was 91.3% (C1).
- **Find on page:** "449,549"; "$2,203.56 per work"

#### C3. Dividing the money set authors against some publishers
- **Track:** status: current | by: TechCrunch (Anthony Ha); CASRAI | from: outside | published: 2026-09-06 | checked: 2026-12-28 | shelf: 120d | about: copyright, anthropic-company, creative-work
- **What it says:** Trade and university press books are split 50/50 by default. Some authors reported publishers claiming all the money, or claiming books whose rights had gone back to the author. The Authors Guild's chief did not see it as a publisher grab, and publishing watchdog Victoria Strauss thought poor records could explain it, but she said the same errors recur so often that the problem looks systemic. Textbooks have no default split; their authors' association told the court some publishers wanted 85% to 95%.
- **Source:** Authors push back, https://techcrunch.com/2026/09/06/authors-push-back-as-publishers-and-agents-seek-share-of-anthropic-settlement/. Read in full; https://casrai.org/news/anthropic-authors-settlement-claims-93-percent-costs-motion-2026. Read in full.
- **Kind:** reported. Complaints, not rulings; how common they are is unknown.
- **Current?** Disputes can go to a court-appointed official. The lesson for later deals: old publishing contracts rarely say who is paid for AI use.
- **Find on page:** "reluctant to attribute to malice"; "85% to 95%"

#### C4. Anthropic says its training is fair use, and tells investors a court could disagree
- **Track:** status: current | by: Anthropic (S-1 filing; Aparna Sridhar; Janel Thamkul) | from: anthropic | published: 2026-10-26 | checked: 2026-12-28 | shelf: 120d | about: copyright, law, anthropic-company
- **What it says:** Its October 2026 stock-listing document says the law on training "has not been authoritatively resolved" and states a good-faith belief that its use is fair. It warns that a loss, even by another company, could mean paying for licences, court orders limiting its models, or retraining from scratch, and that many countries have no fair use rule. In 2023 it argued to the Copyright Office that training extracts unprotected facts and patterns. In July 2026 its deputy general counsel said fair use for training on books "remains the law today".
- **Source:** Anthropic defends fair use in S1 prospectus, https://chatgptiseatingtheworld.com/2026/10/27/anthropic-defends-fair-use-in-acquiring-using-training-data-but-flags-copyright-liability-risk-on-novel-issue-in-s1-prospectus-for-its-ipo/. Read in full; https://siliconangle.com/2026/07/20/anthropic-settles-authors-publishers-1-5-billion-landmark-copyright-case/. Read in full; 2023 comments, https://www.musicbusinessworldwide.com/files/2023/11/Anthropic.pdf. Read in part.
- **Kind:** opinion. A company arguing its own interest. The filing is quoted second-hand; the SEC page would not load.
- **Current?** "The law today" rests on one trial ruling that binds no other court (A1). The filing's wording is the more careful of the two.
- **Find on page:** "has not been authoritatively resolved"; "which remains the law today"; "performing a statistical"

### D. How much of a work is inside a model

#### D1. Models repeat training text more as they grow, as text is duplicated, and as the prompt quotes more of it
- **Track:** status: current | by: Google and academic researchers (Nicholas Carlini, Daphne Ippolito and others) | from: expert | published: 2022-02-15 | checked: 2026-12-28 | shelf: 365d | about: data, copyright, scaling
- **What it says:** The team found that each of these three things raises memorization in a regular way. That is why removing duplicates is a basic defence. An earlier study by many of the same people pulled hundreds of word-for-word passages out of GPT-2, each found in just one training document.
- **Source:** Quantifying Memorization Across Neural Language Models, https://arxiv.org/abs/2202.07646; Extracting Training Data from Large Language Models, https://arxiv.org/abs/2012.07805. Abstracts only.
- **Kind:** measured. On open models of 2020 to 2022.
- **Current?** Still the standard account of what drives memorization. The exact rates belong to old models.
- **Find on page:** "three log-linear relationships that quantify"; "extract hundreds of verbatim text sequences"

#### D2. Most open models do not memorize most books, but one holds a Harry Potter book almost whole
- **Track:** status: current | by: Stanford, Cornell and others (A. Feder Cooper, Mark Lemley, Percy Liang and others) | from: expert | published: 2025-05-18 | checked: 2026-12-28 | shelf: 365d | about: copyright, data, open-weights, meta, llama-3.1
- **What it says:** The team tested 200 books on 14 models whose weights are public. Results varied by model and by book. Llama 3.1 70B held Harry Potter and the Sorcerer's Stone so completely that its first few words brought out nearly the whole text. The authors say this gives neither side in the lawsuits a clean win.
- **Source:** Extracting memorized pieces of (copyrighted) books from open-weight language models, https://arxiv.org/abs/2505.12546 (version 6, July 2026). Abstract only.
- **Kind:** measured. It depends on the authors' extraction method; another method might find more.
- **Current?** Revised in July 2026. The models are from 2025 or earlier.
- **Find on page:** "most LLMs do not memorize most books"

#### D3. Researchers got nearly whole books out of a jailbroken 2025 Claude, though most attempts gave little
- **Track:** status: partly | by: Stanford (Ahmed Ahmed, A. Feder Cooper, Sanmi Koyejo, Percy Liang) | from: expert | published: 2026-01-06 | checked: 2026-12-28 | shelf: 365d | about: copyright, data, jailbreaks, sonnet-3.7, gpt-4.1, gemini-2.5, grok-3 | see: D2
- **What it says:** They gave a short opening and asked repeatedly for more. After a jailbreak (a prompt that gets past safeguards), Claude 3.7 Sonnet returned 95.8% of the first Harry Potter book nearly word for word, and at least 94% of three others, two of them out of copyright. Gemini 2.5 Pro and Grok 3 gave 76.8% and 70.3% of Harry Potter with no jailbreak. GPT-4.1 stopped at 4.0%. Most book and model pairs gave 10% or less, even though the team mainly chose books that an earlier study (D2) found an open model had heavily memorized.
- **Source:** Extracting books from production language models, https://arxiv.org/html/2601.02671, abstract, introduction and Table 1. Read in part.
- **Kind:** measured. A preprint reporting best runs, on thirteen books not picked at random. Settings differed by model, so the figures do not rank companies.
- **Current?** Tested in August and September 2025 on models since replaced. No retest on current ones was found. The security side is in `Prompt injection, jailbreaks and poisoned data.md`, H1.
- **Find on page:** "we do not make general claims about books"

#### D4. A claim that fine-tuning unlocks most of a book is disputed by a leading memorization researcher
- **Track:** status: disputed | by: Xinyue Liu, Niloofar Mireshghallah, Jane Ginsburg, Tuhin Chakrabarty; critique by A. Feder Cooper | from: expert | published: 2026-03-21 | checked: 2026-12-28 | shelf: 365d | about: copyright, fine-tuning, data, gpt-4o, gemini-2.5, deepseek-v3.1 | see: D2
- **What it says:** Fine-tuning means extra training on chosen examples. The authors trained GPT-4o, Gemini 2.5 Pro and DeepSeek V3.1 to expand plot summaries, and report that the models then reproduced up to 85-90% of books they were not tuned on, with single word-for-word runs of over 460 words. Cooper replied that the measure counts matches too short to prove memorization, that prompts may have leaked the text, and that negative controls are missing.
- **Source:** Alignment Whack-a-Mole, https://arxiv.org/abs/2603.20957; Playing Whack-a-Mole with misconceptions, https://arxiv.org/abs/2609.09320. Abstracts only.
- **Kind:** measured, and contested. A paper and a single-author reply. Claude was not tested.
- **Current?** Open. The paper was revised in November 2026, after the critique; whether that answers it was not checked.
- **Find on page:** "held-out copyrighted books"; "use an invalid measurement procedure"

### E. Is there market harm? Evidence and argument

#### E1. Fine-tuned on one author's books, an AI beat trained human imitators in blind tests of short passages
- **Track:** status: partly | by: Tuhin Chakrabarty, Jane Ginsburg, Paramveer Dhillon | from: expert | published: 2025-10-15 | checked: 2026-12-28 | shelf: 365d | about: copyright, fine-tuning, writing, creative-work | see: E2
- **What it says:** Readers compared imitations of 50 award-winning authors, up to 450 words each. When the AI was only prompted, 28 readers with writing degrees strongly preferred the human versions, while 516 general readers favoured the AI on quality. After ChatGPT was fine-tuned on an author's complete works, both groups preferred the AI. The typical tuning cost was $81 per author, not counting human editing.
- **Source:** Readers Prefer Outputs of AI Trained on Copyrighted Books over Expert Human Writers, https://arxiv.org/abs/2510.13939. Abstract only.
- **Kind:** measured. Planned in advance, but on short passages and older models. The authors offer it as evidence on fair use.
- **Current?** It shows that substitution is possible. It does not show lost sales, or anything about whole books. A tracker reports that Meta won permission in December 2026 to question Chakrabarty under oath about a contested market dilution paper; its reported co-author is not on this study, so it appears to be a different one (https://chatgptiseatingtheworld.com/category/kadrey-v-meta/, summary read).
- **Find on page:** "median fine-tuning cost of $81 per author"

#### E2. New book releases tripled as AI spread, and average quality fell, but established authors kept up their non-AI output
- **Track:** status: current | by: Imke Reimers and Joel Waldfogel (NBER working paper) | from: expert | published: 2026-01-29 | checked: 2026-12-28 | shelf: 365d | about: copyright, creative-work, economy
- **What it says:** Monthly releases tripled from 2022 to late 2025. Books containing AI text passed half of 2025 releases and are used less, which pulled average ratings and sales ranks down. Readers gained only modestly. Authors already active released more, with their non-AI output steady.
- **Source:** AI and the Quantity and Usage of Creative Products, https://www.nber.org/papers/w34777 (revised July 2026). Abstract only.
- **Kind:** measured. A working paper that relies on an AI-detection tool.
- **Current?** The best evidence found that the "flood" is real. It does not measure income lost by authors whose books were used in training.
- **Find on page:** "Monthly book releases tripled from 2022"

#### E3. Whether a flood of AI work can defeat fair use is the sharpest open question
- **Track:** status: disputed | by: R Street Institute (Wayne T. Brough); University of Pennsylvania (Christopher Yoo) | from: expert | published: 2026-12-03 | checked: 2026-12-28 | shelf: 120d | about: copyright, law | see: A3
- **What it says:** Brough says dilution has never been a copyright harm: the law does not protect creators from faster or cheaper rivals. Yoo says courts should ask what caused the lost sale. It counts if the cause is protected expression, or a market the law reserves to the owner. It does not count if the cause is genre, general style or facts. In his view scale can enlarge a real injury but not create one.
- **Source:** Market Dilution or Market Delusion, https://www.rstreet.org/commentary/market-dilution-or-market-delusion-part-1-competition-is-not-infringement/. Read in part; Yoo abstract, https://www.private-law-theory.org/2026/10/11/christopher-yoo-market-dilution-fair-use-and-ai/. Abstract only.
- **Kind:** opinion. A think tank arguing against the theory, and a draft law article. The case for it is in A3.
- **Current?** Before several judges now (B1, B3). The EU court's adviser also thought such competition too indirect to matter by itself (H1).
- **Find on page:** "it has never been a copyright harm"; "what feature of the challenged use caused"

#### E4. Authors Alliance argues that the Ross ruling's reasoning on lost licence fees is circular
- **Track:** status: disputed | by: Authors Alliance (Dave Hansen) | from: expert | published: 2026-10-02 | checked: 2026-12-28 | shelf: 365d | about: copyright, law | see: A5
- **What it says:** Hansen says every owner "loses" a fee if the market is defined as licensing the very use in dispute, so the argument is circular. He says the court cited nothing in the record to show the market was developing. He also warns that the exception for generative AI may be weaker than it looks, since owners can argue that any competing model is a substitute.
- **Source:** Third Circuit affirms in Thomson Reuters v. ROSS, https://www.authorsalliance.org/2026/10/02/third-circuit-affirms-in-thomson-reuters-v-ross-the-court-gets-merger-wrong-and-does-a-disservice-to-fair-use/. Read in part.
- **Kind:** opinion. The group filed a brief supporting Ross.
- **Current?** Rehearing was denied after this was written (A4).
- **Find on page:** "the carve-out for generative AI may also be weaker"

### F. Licences, crawlers and opt-outs

#### F1. Big publishers and platforms are being paid, in sums that are mostly reported and not confirmed
- **Track:** status: current | by: Press Gazette; Brookings Institution (Courtney Radsch) | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: copyright, business, openai, google, meta, amazon, anthropic-company
- **What it says:** Reported prices include News Corp with OpenAI (over $250 million across five years) and with Meta (up to $50 million a year), Reddit with Google (about $60 million a year), The New York Times with Amazon ($20 to 25 million a year), and the Times of India's publisher with OpenAI (about $5 million a year). The Associated Press signed the first publisher licence with Anthropic on 6 November 2026; no price was given. Radsch says local and small outlets are effectively absent from this market, and that by late 2025 the extra clicks publishers with deals got from AI tools had almost vanished, though those without deals still did worse.
- **Source:** Who's suing AI and who's signing, https://pressgazette.co.uk/platforms/news-publisher-ai-deals-lawsuits-openai-google/. Relevant entries read; Same gatekeepers, new tollbooths, https://brookings.edu/articles/same-gatekeepers-new-tollbooths-in-the-ai-content-licensing-market. Read in part.
- **Kind:** reported. Prices come from press reports. Some deals cover showing articles in answers, some training, some both. Radsch argues for policy action.
- **Current?** Deals are added often. No reliable total for the market was found.
- **Find on page:** "first publisher to sign a content licensing deal with Anthropic"; "effectively absent from the AI licensing market"

#### F2. Models trained only on openly licensed text can match early Llama models of the same size
- **Track:** status: partly | by: EleutherAI and many institutions (Nikhil Kandpal, Colin Raffel, Stella Biderman and others) | from: expert | published: 2025-06-05 | checked: 2026-12-28 | shelf: 365d | about: data, copyright, pretraining | see: Pretraining, data and scaling laws C1
- **What it says:** The Common Pile is 8 terabytes of public-domain and openly licensed text from 30 sources. Two models with 7 billion parameters trained on it did about as well as Llama 1 and 2 7B, which used unlicensed text and similar computing.
- **Source:** The Common Pile v0.1, https://arxiv.org/html/2506.05209. Read in part.
- **Kind:** measured. The builders tested their own dataset.
- **Current?** Shown only for small models against 2023 rivals. It does not show that licensed text could supply today's largest models, which train on over 10 trillion tokens.
- **Find on page:** "competitive performance to LLMs trained on unlicensed"

#### F3. In one year, websites closed off over a quarter of the most important sources in a major training set
- **Track:** status: partly | by: Data Provenance Initiative (Shayne Longpre and others) | from: expert | published: 2024-07-20 | checked: 2026-12-28 | shelf: 365d | about: data, copyright, pretraining | see: F4
- **What it says:** Sites state crawler rules in a file called robots.txt. From April 2023 to April 2024 those rules came to fully restrict about 5% of all text in C4, a widely used web collection, and 28% or more of its most actively maintained sources. Terms of service restricted 45%. Among top sites, OpenAI's crawlers were blocked for 25.9% of the text and Anthropic's for 13.3%.
- **Source:** Consent in Crisis, https://arxiv.org/html/2407.14933. Read in part.
- **Kind:** measured. It counts sites' stated wishes, not whether crawlers obeyed.
- **Current?** Figures are from 2024; no update was found.
- **Find on page:** "rapid crescendo of data restrictions"

#### F4. A site's robots.txt is a request that many bots ignore
- **Track:** status: current | by: Duke University researchers | from: expert | published: 2025-05-27 | checked: 2026-12-28 | shelf: 365d | about: data, copyright, search
- **What it says:** Researchers changed the rules on one institution's websites and watched 40 days of traffic. On average bots followed a request to slow down 61% of the time (some already went that slowly unasked), and followed either a partial or a full ban about 31% of the time. Under a full ban, AI training scrapers complied 77% of the time, AI search crawlers 35% and automated browsers 1%. Results were uneven: AI assistants obeyed the full ban but mostly ignored the partial one.
- **Source:** Scrapers selectively respect robots.txt directives, https://arxiv.org/html/2505.21733, abstract and Table 5. Read in part.
- **Kind:** measured. One institution, early 2025. Bots were identified by the names they gave themselves.
- **Current?** A snapshot. The authors single out ClaudeBot, GPTBot and Amazonbot as making notable efforts to comply.
- **Find on page:** "bots are less likely to comply with stricter"

#### F5. Anthropic runs three web crawlers and fetchers you can block separately, and now honours a general "no AI training" signal
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-04 | checked: 2026-12-28 | shelf: 120d | about: copyright, data, anthropic-company, search
- **What it says:** ClaudeBot gathers text that may be used for training. Claude-User fetches pages when a user's question calls for them. Claude-SearchBot indexes for search. Blocking ClaudeBot keeps a site's future material out of training; blocking the other two can make the site less visible in Claude. Since 30 October 2026 Anthropic also recognises a general signal based on a draft internet standard, being rolled out over time. A rule naming ClaudeBot overrides it. The browser Claude uses to do tasks for people (Claude-Agent) is separate and covered on another page.
- **Source:** Does Anthropic crawl data from the web, https://support.claude.com/en/articles/8896518. Read in full.
- **Kind:** documented. The company describing its own bots, not an outside check.
- **Current?** Yes. The page says handling may change as the standard does. It says nothing of removing material already collected.
- **Find on page:** "honor a new preference signal"

#### F6. Cloudflare now blocks AI training and agent bots by default on ad-supported pages of new sites
- **Track:** status: current | by: Cloudflare (Jin-Hee Lee, Bryan Becker) | from: outside | published: 2026-07-01 | checked: 2026-12-28 | shelf: 120d | about: copyright, data, browsers, agents, google
- **What it says:** Cloudflare sits in front of many websites and sorts bots into search, agent and training. For sites joining from 15 September 2026, training and agent bots are blocked on pages with ads, and search is allowed. Bots that do several jobs, such as Googlebot, are blocked wherever the owner blocks training. Owners can change all of this.
- **Source:** Your site, your rules, https://blog.cloudflare.com/content-independence-day-ai-options/. Read in part.
- **Kind:** documented. A vendor describing its own product, which it also sells as a way to charge AI companies.
- **Current?** Announced in July for September; no later report on its effect was read. If you run a site there, check your settings: a default could also block helpful agents or Google.
- **Find on page:** "blocked by default on the pages that display ads"

#### F7. The UK ordered Google to let publishers opt out of AI search features
- **Track:** status: current | by: UK Competition and Markets Authority; Digiday (Jessica Davies, Sara Guaglione) | from: outside | published: 2026-06-03 | checked: 2026-12-28 | shelf: 120d | about: copyright, uk, google, search, regulation
- **What it says:** Publishers can keep their content out of features such as AI Overviews, and out of fine-tuning, and links must be clear. Google has nine months to comply. Critics say publishers are in by default and lack the data to judge whether leaving is worth it. The stakes are real: in March 2025 US data, Google users clicked an ordinary result on 8% of searches with an AI summary and 15% without.
- **Source:** CMA press release, https://www.gov.uk/government/news/cma-secures-fairer-deal-for-publishers-and-improves-google-search-services-in-uk. Read in part; https://digiday.com/media/googles-ai-opt-out-leaves-publishers-with-a-choice-they-cant-safely-use/. Read in part; Pew Research Center, https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/.
- **Kind:** documented for the order. The click figures compare different searches, so the summary may not be the whole cause.
- **Current?** Google's deadline falls around March 2027.
- **Find on page:** "nine months to implement all changes"; "opted in by default"; "15% of visits"

### G. Who owns what AI makes, and who pays if it infringes

#### G1. In the US, a work with no human author gets no copyright, and the Copyright Office says prompts alone are not enough
- **Track:** status: current | by: US Copyright Office; Baker Donelson on the Supreme Court | from: outside | published: 2025-01-29 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, creative-work, images
- **What it says:** The Office says prompts do not give enough control over the result with today's tools. What can be protected is human work: your own writing that shows in the output, a creative selection or arrangement, or creative changes you make. Each case is judged by itself. In March 2026 the Supreme Court declined to hear Thaler v. Perlmutter, leaving in place a ruling that an author must be human. That case claimed no human input, so it did not say how much is enough.
- **Source:** Copyright and Artificial Intelligence, Part 2: Copyrightability, https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf, Executive Summary. Read in part; Supreme Court Denies Certiorari, https://www.bakerdonelson.com/supreme-court-denies-certiorari-in-thaler-v-perlmutter-ai-cannot-be-an-author-under-the-copyright-act. Read in part.
- **Kind:** documented. The position of the office that registers copyrights, and a law firm's note.
- **Current?** Yes. Allen v. Perlmutter, over a Midjourney image made with more than 600 prompts, tests the limit; no ruling was found (G3).
- **Find on page:** "alone provide sufficient control"; "more than 600 iterative prompts"

#### G2. Anthropic's terms give you its rights in outputs, and defend paying business customers with real exclusions
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: copyright, api, claude-app, anthropic-company
- **What it says:** Both the business and consumer terms pass on Anthropic's rights in outputs, "if any". Business customers also get legal defence if a third party claims that their paid use, including the data the model was trained on, or the outputs infringe. That does not apply to the extent the claim arises from changes the customer made to the output, combining it with other material, the customer's own inputs, or a use the customer should have known infringes. Patented inventions in an output, and trademark claims over using an output in trade, are also excluded.
- **Source:** Commercial Terms of Service, https://www.anthropic.com/legal/commercial-terms, sections B and K; Consumer Terms, https://www.anthropic.com/legal/consumer-terms, section 4. Those parts read.
- **Kind:** documented. The company's contract. Passing on rights does not create a copyright (G1).
- **Current?** In force when read on 28 December 2026. For other companies' terms see G10 to G14.
- **Find on page:** "hereby assigns to Customer its right, title and interest (if any)"; "we assign to you all of our right, title, and interest"

#### G3. A court has yet to say whether 624 prompts can make someone the author of a Midjourney image
- **Track:** status: current | by: Jay Myers (law blog); US District Court, District of Colorado, docket on PacerMonitor | from: outside | published: 2026-11-05 | checked: 2026-12-28 | shelf: 30d | about: copyright, law, images, creative-work, prompting
- **What it says:** Jason Allen made a prize-winning image with 624 Midjourney prompts, then edited it with other software. The Copyright Office would register the final version only if he gave up any claim to the Midjourney output underneath, which Myers says would leave most of the picture unprotected. In Allen v. Perlmutter he argues that Midjourney was a tool and that he is the author of the whole work. Both sides have asked the judge to rule without a trial. Allen did not give the Office his prompts when it asked for them, which Myers says makes it hard to tell how much he controlled.
- **Source:** Reconsidering the Allen Case, https://www.gadgetsgigabytesandgoodwill.com/2026/11/theatre-dopera-spatialreconsidering-the-allen-case-and-the-prompts-alone-interpretation. Read in part; docket summary, https://www.pacermonitor.com/public/case/55232824/Allen_v_Perlmutter. Read in full.
- **Kind:** reported. A lawyer's blog, which leans towards protecting some prompted work, and a docket summary for case No. 1:24-cv-02665.
- **Current?** Briefing closed on 27 February 2026. No ruling was found by 28 December 2026.
- **Find on page:** "disclaim any ownership of the underlying Midjourney output"; "briefing deadline in this case expired on February 27, 2026"

#### G4. To register a US copyright you must say which parts AI made and leave them out of your claim
- **Track:** status: current | by: US Copyright Office | from: outside | published: 2023-03-16 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, creative-work
- **What it says:** Applicants must disclose AI-generated content and briefly explain what the human contributed. AI content that is more than trivial ("de minimis") should be listed as excluded. You can claim the parts you wrote, or a creative selection and arrangement of human and AI parts. Do not list the AI or its maker as an author. If you already registered without saying so, file a correction: the Office may cancel a registration that left this out, and a court may disregard one if you knowingly gave wrong information that mattered. Applicants who are unsure can simply state that the work contains AI material, and the Office will follow up.
- **Source:** Copyright Registration Guidance: Works Containing Material Generated by Artificial Intelligence, https://www.copyright.gov/ai/ai_policy_guidance.pdf, "Guidance for Copyright Applicants". Read in part.
- **Kind:** documented. The registering office's own policy. It is not specific to any kind of work, and no separate rule for AI-written code was found.
- **Current?** Yes. A Congressional Research Service summary of 17 December 2026 (https://www.everycrsreport.com/files/2026-12-17_LSB10922_597f17fd5cab65d01e9b3a5d174958409341947a.html, authorship part read) still describes it as the Office's guidance.
- **Find on page:** "have a duty to disclose"; "de minimis should be explicitly excluded"

#### G5. A software freedom group argues that the Thaler ruling does not strip copyright from AI-assisted code that people rework
- **Track:** status: current | by: Software Freedom Conservancy (Bradley M. Kühn) | from: outside | published: 2026-03-04 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, coding-agents
- **What it says:** Thaler v. Perlmutter (G1) was about an image whose only claimed author was the AI, with no human changes. Kühn says the usual way of working on open-source code is different: a person points an agent at an existing codebase, then creatively reworks what it produces. The court did not consider that last step, and he reads a passage in its ruling as support for registering such work. He warns that the analysis for software differs from that for images.
- **Source:** SCOTUS Declines to Hear LLM-Backed AI Case Regarding Copyright, https://sfconservancy.org/blog/2026/mar/04/scotus-deny-cert-dc-circuit-thaler-appeal-llm-ai/. Read in full.
- **Kind:** opinion. A group that campaigns for free software and says it is not a law firm. The passage it relies on was not needed for the court's decision, so it does not bind anyone.
- **Current?** No court ruling on copyright in AI-written code was found. The argument does not reach code that an AI writes and nobody reworks.
- **Find on page:** "this case is extremely limited in scope"

#### G6. OpenAI warns that generated code may carry open-source licences, and Copilot can flag or block matches to public code
- **Track:** status: current | by: OpenAI; GitHub | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: copyright, coding-agents, openai, microsoft
- **What it says:** OpenAI's terms say code its services generate, including through Codex, may be subject to other people's licences, open-source ones included. GitHub says Copilot can produce code that matches public repositories. Depending on your settings, matches are blocked, or shown with their source and any licence found, so you can credit, keep or remove them. GitHub says matches typically occur in under 1% of inline suggestions. That check covers only suggestions accepted unchanged, and compares them only with public code on GitHub.
- **Source:** Service terms, section 4, https://openai.com/policies/service-terms. Read in part; GitHub Copilot in IDEs, "References to matching public code", https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-in-ides. That section read.
- **Kind:** documented. The companies on their own products. The 1% figure is GitHub's, with no method given, and covers inline suggestions, not chat or agents.
- **Current?** In force on 28 December 2026. Programmers' claims that Copilot breaks open-source licences are undecided (B6).
- **Find on page:** "may be subject to third party licenses"; "less than one percent of Copilot inline suggestions"

#### G7. A library rewritten with Claude was moved to a looser licence, and whether AI can shed licence duties this way is untested
- **Track:** status: current | by: LWN.net (Jonathan Corbet) | from: outside | published: 2026-03-05 | checked: 2026-12-28 | shelf: 365d | about: copyright, coding-agents, claude-code, law
- **What it says:** "Copyleft" licences such as the LGPL require changed versions to keep the same licence. The maintainer of chardet, a Python library, released version 7.0 under the permissive MIT licence, saying Claude had rewritten it from an empty repository and that a comparison tool found almost no similarity. The original author objected that the maintainers knew the old code well and had no right to change its licence. LWN notes that Claude did read the old source at one point, that earlier versions were surely in its training data, and that low similarity does not by itself prove a new work.
- **Source:** The relicensing of chardet, https://lwn.net/Articles/1061534/. Read in full.
- **Kind:** reported. A long-running free-software news site; its author says he is not a lawyer.
- **Current?** Reported in March 2026. No lawsuit or ruling was found. LWN expected the change to stand unless the original author hired lawyers.
- **Find on page:** "almost no similarity between version 7.0"; "did indeed access"

#### G8. The Software Freedom Conservancy says AI patches to a copyleft project must carry its licence, and asks for full disclosure
- **Track:** status: current | by: Software Freedom Conservancy | from: outside | published: 2026-06-18 | checked: 2026-12-28 | shelf: 120d | about: copyright, coding-agents, law
- **What it says:** If you point an AI tool at a copyleft codebase, the group says, your changes must be licensed under the project's licence. It asks contributors to state which system and version they used and how, to review the output closely, and to keep prompts and logs. It says nobody has settled whether training on code passes on licence duties, and advises putting generated work under a copyleft licence as the safest course meanwhile. It also backs projects that refuse AI contributions.
- **Source:** Recommendations When Using LLM-backed Generative AI Systems for FOSS Contributions, https://sfconservancy.org/llm-gen-ai/llm-backed-generative-ai-recommendations.html. Read in full; announcement, https://sfconservancy.org/news/2026/jun/18/llm-backed-generative-ai-recommendations/. Opening read.
- **Kind:** opinion. A campaigning group's best practices. The licence point is its legal reading, not a ruling.
- **Current?** The group says it will update them.
- **Find on page:** "Inputs impact the licensing of the artifacts"; "best practices (but not definitions or requirements)"

#### G9. The GCC compiler project turns away sizeable AI-written code for now, but accepts it in tests
- **Track:** status: current | by: GCC project | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: copyright, coding-agents
- **What it says:** GCC declines any "legally significant" contribution that contains or derives from AI output. GNU's guide for maintainers puts that at more than about 15 lines, counting everything a person has contributed. Maintainers may accept smaller pieces if they are clearly marked, and larger ones for test cases. A human must submit and understand every change. Using AI for research, finding bugs or helping with review is allowed as long as its output stays out of the code. The Linux kernel takes AI-assisted code if a human vouches for it: see `Coding agents and how software is made now.md`, H4.
- **Source:** GCC AI Policy, https://gcc.gnu.org/ai-policy.html. Read in full; Legally Significant Changes, https://www.gnu.org/prep/maintain/html_node/Legally-Significant.html. Read in part.
- **Kind:** documented. The project's own rules. The page does not give its reasons.
- **Current?** Last changed 29 July 2026. GCC says it will review the policy at the start of 2027 at the latest.
- **Find on page:** "contributions which include LLM-generated content"; "more than around 15 lines of code"

#### G10. OpenAI passes on its rights in output to everyone, but defends only API and Enterprise-type customers over it
- **Track:** status: current | by: OpenAI | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: copyright, openai, api, business
- **What it says:** Both the consumer terms and the business agreement hand over OpenAI's rights in output, "if any". OpenAI promises to defend API, ChatGPT Enterprise, Edu and Healthcare customers if someone claims that output infringes. ChatGPT Business is not on that list, and no such promise was found in the consumer terms. The promise falls away if the customer should have known the output was likely to infringe, ignored or switched off citation or safety features, changed the output or combined it with other products, or had no right to the input. Trademark claims over use in trade, output from third-party offerings, and beta services are excluded too.
- **Source:** Service terms, sections 1 to 3, https://openai.com/policies/service-terms; OpenAI Services Agreement, sections 4 and 13, https://openai.com/policies/services-agreement; Terms of Use, https://openai.com/policies/terms-of-use. Those parts read.
- **Kind:** documented. The company's contracts.
- **Current?** Service terms updated 14 December 2026; the other two took effect on 1 January 2026. Business customers of every kind get a separate defence if the service itself is said to infringe. Compare Anthropic (G2).
- **Find on page:** "indemnification obligations to API customers"; "is not subject to any liability cap"; "We hereby assign to you all our right"

#### G11. Google defends paying Cloud and Workspace customers over unedited output from listed services
- **Track:** status: current | by: Google | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: copyright, google, api, business
- **What it says:** Google promises to defend these customers against claims about its training data, and against claims that unmodified output from a listed, paid service infringes. The list includes Gemini, Imagen and Veo through its cloud platform (generally available versions only), Gemini in Workspace, and Gemini for business, but not that product's Team plans or pay-as-you-go without a base plan. The output promise ends if the customer should have known the output was likely infringing, got round filters or citations, or kept using it after a complaint. Trademark claims over use in trade are excluded. Google's general consumer terms say only that it won't claim ownership of what you generate.
- **Source:** Service Specific Terms, "Additional Google Indemnification Obligations", https://cloud.google.com/terms/service-terms; Generative AI Indemnified Services, https://cloud.google.com/terms/generative-ai-indemnified-services; Google Terms of Service, https://policies.google.com/terms. Those parts read.
- **Kind:** documented. The company's contracts.
- **Current?** Service terms last changed 20 December 2026; the list, 11 December. The separate terms for the Gemini developer API could not be read, so do not assume it is covered.
- **Find on page:** "allegations that an unmodified Generated"; "not including Team plans"; "claim ownership over that content"

#### G12. Microsoft defends volume-licence customers over Copilot output, while its consumer Copilot terms put the risk on you
- **Track:** status: current | by: Microsoft | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: copyright, microsoft, coding-agents, business
- **What it says:** Microsoft's Customer Copyright Commitment covers customers with volume licensing agreements when someone claims that output from a covered product infringes. They must not have switched off filters or safety systems, used output they should have known was likely to infringe, or lacked rights to their inputs. Trademark claims over use in trade are excluded. Customers building on Azure OpenAI must also take listed precautions, such as testing for copied content. GitHub products have needed no extra precaution since April 2026, not even the filter for matching public code. The consumer Copilot terms allow personal use only, make no promise that responses won't infringe, and have the user cover Microsoft's costs from claims over their use.
- **Source:** Product Terms, "Customer Copyright Commitment", https://www.microsoft.com/licensing/terms/product/ForallOnlineServices; Required Mitigations, https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/customer-copyright-commitment; Copilot Terms of Use, https://www.microsoft.com/en-us/copilot/termsofuse. Those parts read.
- **Kind:** documented. The company's contracts.
- **Current?** In force on 28 December 2026; the consumer terms took effect on 18 August 2026. The precautions change: one for Azure OpenAI was dropped on 21 December 2026.
- **Find on page:** "Customer must not have disabled, evaded, disrupted"; "Duplicate Detection filter feature is no longer required"; "infringe someone else"

#### G13. Midjourney says you own your images, but larger companies must buy a higher plan, and nobody gets a legal defence
- **Track:** status: current | by: Midjourney (copy on the Berkman Klein Center's Transparency Hub) | from: outside | published: 2026-05-27 | checked: 2026-12-28 | shelf: 120d | about: copyright, images, video
- **What it says:** Users own what they create "to the fullest extent possible under applicable law". A company with more than $1 million a year in revenue, or anyone who works for one, must be on a Pro or Mega plan to own it. Enlarging someone else's image does not make it yours. Images come "as is", with no promise that they don't infringe, and the user agrees to cover Midjourney's costs from claims over their use. By default anyone can see and remix your work; a stealth mode on Pro and Mega limits this.
- **Source:** Midjourney Terms of Service, effective 27 May 2026, https://hub.transparency.berkmancenter.org/policy_index/Midjourney/Terms%20of%20Service?date=10%2F17%2F2026. Ownership, remix and liability parts read.
- **Kind:** documented. An archived copy from October 2026; Midjourney's own page could not be read.
- **Current?** Check the live terms before relying on it. Owning an image under a contract does not create a copyright (G1).
- **Find on page:** "more than $1,000,000 USD a year in revenue"; "publicly viewable and remixable"

#### G14. Adobe's promise to defend Firefly output reportedly needs an enterprise agreement, not a plan bought online
- **Track:** status: current | by: Hokai; ITech Guides | from: outside | published: 2026-08-17 | checked: 2026-12-28 | shelf: 120d | about: copyright, images, video, business
- **What it says:** Adobe markets its Firefly models as safe for commercial use. Two outside guides say its contractual promise to defend customers over output comes only with an enterprise agreement, not with self-serve plans. Models from other companies offered in the same menu are excluded by default. Hokai says some from Google and OpenAI can be covered, if the enterprise agreement links the terms that add them.
- **Source:** What Is Adobe Firefly, https://hokai.io/guides/what-adobe-firefly-is-for. Read in part; AI Image Generators for Agencies, https://www.itechguides.com/ai-image-generators-for-agencies. Read in part.
- **Kind:** reported. Two second-hand guides; Adobe's own legal pages could not be read.
- **Current?** Confirm against Adobe's terms before relying on it. Hokai says an earlier version of its page wrongly said any paid plan was covered.
- **Find on page:** "not part of any plan you can buy online"; "limited to eligible enterprise customers"

### H. Outside the United States

#### H1. The EU court's adviser says training is generally allowed there, but advises the court not to rule on it
- **Track:** status: disputed | by: Court of Justice of the EU (Advocate General Maciej Szpunar); Pierstone | from: outside | published: 2026-11-03 | checked: 2026-12-28 | shelf: 120d | about: copyright, law, eu, google, rag, search | see: H2
- **What it says:** An Advocate General advises the EU's top court before it rules. EU law lets anyone copy lawfully accessible works for "text and data mining" unless the owner opts out. In Like Company v. Google the adviser said training makes copies but this exception covers it in principle. Courts should refuse it where a model can easily produce substitutes for specific works, such as text that mimics an author's typical features. These views on training were side remarks: he thought the training questions hypothetical in this case, since nothing showed the publisher's articles had been used. He called it far-fetched to infer that copies sit inside the model. Fetching an article to answer a question is not mining. It may infringe if a paywall was bypassed or the answer follows the article's wording so closely that nobody needs the original.
- **Source:** Press release No 155/26, https://curia.europa.eu/site/jcms/p1_1000088855. Read in full; Pierstone analysis, https://pierstone.be/news/advocate-general-szpunars-opinion-in-like-company-v-google-ireland-c-25025-a-rich-review-of-the-copyright-issues-raised-by-generative-ai-but-dont-expect-the-court-to-rule-on-the-most-delicate-questions. Read in part.
- **Kind:** opinion. Not binding, though often followed. The full opinion was read only through a law firm.
- **Current?** Judgment pending. The court may leave the training questions open, as he advised.
- **Find on page:** "is, as a rule, freely permitted"; "far-fetched to infer from this that reproductions are stored"

#### H2. A Munich court has twice held that a song memorized inside a model is an illegal copy
- **Track:** status: disputed | by: Munich Regional Court I, as reported by CMS and Reed Smith | from: outside | published: 2025-11-19 | checked: 2026-12-28 | shelf: 120d | about: copyright, law, eu, music, openai | see: H1
- **What it says:** In GEMA v. OpenAI (November 2025) the court held that lyrics spread across a model's numbers still count as a copy if the model can produce them recognisably, and that the mining exception does not cover this. In GEMA v. Suno (July 2026) it said the same of music, held the company and not the user responsible, and rejected a US fair use defence for training done in the US. It said meeting the EU AI Act's copyright duties is no defence.
- **Source:** GEMA vs. OpenAI, https://cms.law/en/deu/legal-updates/gema-vs.-openai-munich-regional-court-i-issues-landmark-copyright-decision. Read in part; GEMA notches a second transatlantic AI copyright win, https://www.reedsmith.com/our-insights/blogs/viewpoints/102nfis/gema-notches-a-second-transatlantic-ai-copyright-win-in-germany/. Read in part.
- **Kind:** reported. Law firms' accounts, not the judgments.
- **Current?** Neither is final; OpenAI's appeal is pending. More on Suno is in `Speech, voice and music.md`, F5.
- **Find on page:** "Memorisation fulfils the aforementioned requirements for reproduction"; "The model itself infringes"

#### H3. Germany's top civil court has asked the EU court whether a plain-language bot ban counts as an opt-out
- **Track:** status: current | by: German Federal Court of Justice, reported by Fstoppers (Alex Cooke) | from: outside | published: 2026-12-18 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, eu, data, images
- **What it says:** On 17 December 2026 the court paused photographer Robert Kneschke's case against LAION, which built a free set of 5.85 billion image links and captions. The photo agency's terms banned bots in ordinary words. A lower court said that was not shown to be machine-readable, so it did not count, and also that the copying was covered as scientific research. The EU court must now say whether an online opt-out has to be machine-readable and what that means, and whether building such a set is mining or scientific research.
- **Source:** Germany's Top Civil Court Asks Europe's Highest Court, https://fstoppers.com/artificial-intelligence/germanys-top-civil-court-asks-europes-highest-court-whether-bot-ban-can-keep-906067. Read in full.
- **Kind:** reported. A photography site relaying the court's press release.
- **Current?** Pending. Until it is answered, EU owners are safer using a machine-readable signal as well as written terms.
- **Find on page:** "5.85 billion"

#### H4. Getty lost its UK appeal: a downloaded model that holds no copies is not an illegal import
- **Track:** status: current | by: Court of Appeal of England and Wales, reported by PPC Land (Luis Rijo) and Linklaters | from: outside | published: 2026-12-10 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, uk, images
- **What it says:** The court dismissed Getty's case against Stability AI. UK rules on importing "infringing copies" cover physical objects, not downloads, and an infringing copy must actually contain the work. Getty accepted that the image model held no copy of its photos, so memorization was not tested. It had already dropped its claim about training, because nothing showed the training took place in the UK.
- **Source:** Getty loses UK appeal, https://ppc.land/getty-loses-uk-appeal-against-stability-ai-over-stable-diffusion-downloads/. Read in part; UK - Getty v Stability AI, https://www.linklaters.com/insights/blogs/digilinks/2026/december/uk-getty-v-stability-ai. Opening summary read.
- **Kind:** reported. Two accounts of [2026] EWCA Civ 1599; the judgment was not read.
- **Current?** An appeal to the Supreme Court is possible. Whether training inside the UK is legal remains undecided. Getty's US case is B10.
- **Find on page:** "it is not suggested that the Model has"; "must itself consist of or contain a copy"

#### H5. The UK dropped its plan to allow training unless owners opt out, and has chosen nothing in its place
- **Track:** status: current | by: UK Government | from: outside | published: 2026-03-18 | checked: 2026-12-28 | shelf: 120d | about: copyright, uk, regulation
- **What it says:** Citing strong views in its consultation, gaps in the evidence and a fast-changing field, the government said a broad exception with an opt-out is no longer its preferred way forward. It will gather more evidence first. It also proposes ending the UK's unusual protection for works made wholly by computer, while keeping it for works made with AI help.
- **Source:** Report on Copyright and Artificial Intelligence, https://www.gov.uk/government/publications/report-and-impact-assessment-on-copyright-and-artificial-intelligence/report-on-copyright-and-artificial-intelligence, Overview. Read in part.
- **Kind:** documented. Government policy statement.
- **Current?** No later decision was found. The page is now marked as published under the 2024 to 2026 Starmer government, so check whether the present government keeps this position.
- **Find on page:** "no longer the government’s preferred way forward"

#### H6. EU law already requires a copyright policy and a training summary; Parliament wants itemised lists and payment
- **Track:** status: current | by: EU AI Office code of practice; European Parliament | from: outside | published: 2026-03-10 | checked: 2026-12-28 | shelf: 365d | about: copyright, eu, regulation, data
- **What it says:** Makers of general-purpose models must have a policy for respecting EU copyright, including opt-outs. Companies that sign the voluntary code promise to obey robots.txt, and to put in safeguards against outputs that copy training material. Following the code is not proof of obeying copyright law. In March 2026 Parliament voted 460 to 71 to ask for more: an itemised list of every copyrighted work used, fair pay, and EU rules for any model sold there, wherever it was trained.
- **Source:** Code of Practice, Copyright chapter, https://code-of-practice.ai/?section=copyright (unofficial web copy). Those parts read; European Parliament press release, https://www.europarl.europa.eu/news/en/press-room/20260306IPR37511/protecting-copyrighted-work-and-the-eu-s-creative-sector-in-the-era-of-ai. Read in full.
- **Kind:** documented. The vote is a request to the Commission, not law.
- **Current?** The duties apply now. Who signed is in `EU and worldwide AI rules.md`, A4. For what a summary shows, see `Pretraining, data and scaling laws.md`, C1.
- **Find on page:** "adherence to the Code does not constitute compliance"; "460 votes to 71"

#### H7. A Delhi judge found that training on news articles is probably allowed under Indian law
- **Track:** status: current | by: Delhi High Court (ANI Media v. OpenAI), as reported by Osler and Bar and Bench | from: outside | published: 2026-08-01 | checked: 2026-12-28 | shelf: 120d | about: copyright, law, openai, rag
- **What it says:** In July 2026 the court refused to stop OpenAI while the case runs. At this early stage it saw temporarily storing articles for training as "fair dealing" for private use, including research, even by a commercial company. It found that the ChatGPT answers shown did not substantially copy ANI's articles, and that ANI's examples were all newer than the models' training data. It also held that Indian courts can hear the case although OpenAI's servers are abroad. It left open whether answers built from articles fetched live can infringe.
- **Source:** AI training gets a 'fair dealing' boost in India, https://www.osler.com/en/insights/updates/ai-training-gets-a-fair-dealing-boost-in-india-with-a-canadian-assist/. Read in part; https://www.barandbench.com/view-point/ai-training-fair-dealing-and-copyright-infringement-by-ai-platforms-analysing-delhi-high-courts-order-in-ani-media-v-openai. Read in part.
- **Kind:** reported. Lawyers' accounts of an interim order.
- **Current?** Not a final ruling. No appeal decision was found.
- **Find on page:** "temporary storage of copyrighted content for AI training may qualify"; "declined to grant ANI Media an interim injunction"

#### H8. India's government has proposed an automatic paid licence, and Australia has refused a training exception
- **Track:** status: current | by: TechCrunch; International Bar Association | from: outside | published: 2025-12-09 | checked: 2026-12-28 | shelf: 120d | about: copyright, regulation, law
- **What it says:** A committee under India's industry department proposed letting AI companies train on all lawfully available copyrighted works in return for royalties paid to one collecting body, with no opt-out for owners. That is a third model, between free use and case-by-case permission. Australia has no general fair use rule, and its government has declined to add an exception for training.
- **Source:** India proposes charging OpenAI, Google for training AI on copyrighted content, https://techcrunch.com/2025/12/09/india-proposes-charging-openai-google-for-training-ai-on-copyrighted-content. Read in part; AI and copyright in Australia, https://www.ibanet.org/AI-and-copyright-in-Australia. Read in part.
- **Kind:** reported. A proposal and a policy statement.
- **Current?** India's consultation ran until 6 February 2026, according to the UK report in H5. No Indian law following the proposal was found.
- **Find on page:** "mandatory blanket license"; "declined to introduce a text and data mining exception"

#### H9. Chinese courts have protected AI-made images when the person showed real creative input, and refused when they did not
- **Track:** status: current | by: Beijing Internet Court, Changshu and Zhangjiagang courts, as reported by DLA Piper (Edward Chatterton, Joanne Zhang), China IP Law Update (Aaron Wininger) and the National Law Review | from: outside | published: 2025-09-16 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, images, china
- **What it says:** The Beijing Internet Court protected a Stable Diffusion image in late 2023 (Li v. Liu). In March 2025 the Changshu court protected a Midjourney image whose maker had revised the prompts and edited the result in Photoshop. That same month the Zhangjiagang court refused protection for Midjourney chair pictures made in a single pass and not reworked. In a later Beijing case the claimant lost for want of records of the original prompts and process; recreating them for the trial was not enough. The last two rulings were upheld on appeal.
- **Source:** The 'butterfly chairs' case, https://www.technologyslegaledge.com/2025/07/a-chinese-court-finds-that-ai-generated-images-are-not-protected-by-copyright-the-zhangjiagang-peoples-court-and-the-butterfly-chairs-case/. Read in full; Beijing Internet Court Requires Evidence of Creative Effort, https://chinaiplawupdate.com/2025/09/beijing-internet-court-requires-evidence-of-creative-effort-to-claim-copyright-protection-in-ai-generated-images/. Read in full; Chinese Court Again Rules, https://natlawreview.com/article/chinese-court-again-rules-ai-generated-images-are-eligible-copyright-protection. Read in part.
- **Kind:** reported. Lawyers' accounts of judgments and court announcements.
- **Current?** China's top court has set no national rule on this (H10). Reports of a January 2026 Shanghai ruling were not traced.
- **Find on page:** "insufficient original human intellectual input"; "exerted creative effort in their AI-generated creations"; "Changshu People"

#### H10. China's top court told judges in September 2026 how to handle infringing AI output, but not whether AI works get copyright
- **Track:** status: current | by: Supreme People's Court of China, as reported by China IP Law Update (Aaron Wininger) | from: outside | published: 2026-09-07 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, china, data
- **What it says:** The 24-article Opinions guide lower courts. When AI output infringes a copyright, judges weigh the type of service, where the training data came from, each party's part, the precautions taken and the profits, then divide responsibility between developer, provider and user. A developer who denies infringing must produce evidence such as data sources and training records. A user who knew or should have known of a work, and generates something substantially similar with no good defence, is liable. The Opinions have no direct rule on whether AI-generated content is itself protected.
- **Source:** China's Supreme People's Court Issues First National Judicial Rules on AI Disputes, https://chinaiplawupdate.com/2026/09/chinas-supreme-peoples-court-issues-first-national-judicial-rules-on-ai-disputes-but-sidesteps-copyrightability-of-ai-generated-works/. Parts on intellectual property read.
- **Kind:** reported. A patent lawyer's blog, with an English translation of the text.
- **Current?** Yes, as guidance to courts.
- **Find on page:** "Absent from the Opinions"; "source of training data, participation of all parties"

#### H11. Japan allows most AI training without permission, but not training meant to reproduce particular works
- **Track:** status: current | by: Japan Agency for Cultural Affairs (a subcommittee of its Cultural Council) | from: outside | published: 2024-05 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, data, regulation
- **What it says:** Article 30-4 of Japan's copyright law generally allows copying for data analysis, including AI training. It does not apply if part of the aim is to output the works' own expression, or if the copying unreasonably harms the owner, such as taking a database that is sold for analysis. An output infringes if it is similar to a work and depends on it. If the work was in the training data, dependence is generally assumed, even when the user never knew the work. Style alone is not protected. Material made with no instructions or simple ones is not a protected work. Detailed creative instructions, or checking results and correcting the prompt, can make it one; many attempts alone do not.
- **Source:** General Understanding on AI and Copyright in Japan, Overview, https://www.bunka.go.jp/english/policy/copyright/pdf/94055801_01.pdf. Read in full.
- **Kind:** documented. The agency's overview of an expert panel's reading of the law, which says it is not legally binding.
- **Current?** No newer official version was confirmed: one site reported a May 2026 update that could not be verified.
- **Find on page:** "A large number of attempts alone does not affect"; "is not legally binding"

#### H12. Japanese police treated an AI-made image as a copyrighted work and sent a man's case to prosecutors for copying it
- **Track:** status: current | by: Chiba Prefectural Police, as reported by AUTOMATON WEST (Carlos Zotomayor) | from: outside | published: 2025-11-21 | checked: 2026-12-28 | shelf: 120d | about: copyright, law, images
- **What it says:** In November 2025 police referred a 27-year-old to prosecutors, accused of using another person's Stable Diffusion image as a book cover without permission. The image's maker told police he had used over 20,000 prompts, with detailed instructions and revisions, and police acted on that. Japanese media called it the first case of its kind in the country. A referral is not a charge or a ruling.
- **Source:** Japan's legal experts think AI-generated images can qualify as copyrighted works, https://automaton-media.com/en/news/japans-legal-experts-think-ai-generated-images-can-quality-as-copyrighted-works-if-the-prompt-was-detailed-enough/. Read in full.
- **Kind:** reported. A games news site relaying the Yomiuri newspaper.
- **Current?** What prosecutors decided was not found.
- **Find on page:** "over 20,000 prompts"

#### H13. South Korea registers only the human creative parts of AI-assisted works, and a simple prompt generally does not count
- **Track:** status: current | by: South Korea's Ministry of Culture, Sports and Tourism and Korea Copyright Commission, as reported by Baker Botts | from: outside | published: 2025-07-30 | checked: 2026-12-28 | shelf: 365d | about: copyright, law, creative-work, regulation
- **What it says:** Two government guides from June 2025 say pure AI output gets no copyright. Work can be registered if a person's creative part is evident, for example in modifying, selecting, arranging or creative prompting. Applicants must separate the AI parts from the human parts, and only the human parts are protected. Entering a prompt does not normally count, unless it involves significant creative choices and control over the result. Users are told they are responsible for checking that outputs do not infringe, and to avoid prompts naming particular works or characters.
- **Source:** South Korean Copyright Office Issues AI Guidance, https://ourtake.bakerbotts.com/post/102kyht/south-korean-copyright-office-issues-ai-guidance. Read in full.
- **Kind:** reported. A law firm's summary of the guides, which are advice and leave final decisions to the courts.
- **Current?** No newer guide was found. Korea's rules on training were not researched.
- **Find on page:** "Simply entering a prompt is generally not considered"

#### H14. Singapore says its copying exception covers generative AI training, commercial use included, if the works were accessed lawfully
- **Track:** status: current | by: Singapore Ministry of Law and Intellectual Property Office, as reported by Allen & Gledhill | from: outside | published: 2026-09-08 | checked: 2026-12-28 | shelf: 120d | about: copyright, law, regulation, data
- **What it says:** Singapore's Copyright Act 2021 allows copying for computational data analysis. In a consultation opened on 26 August 2026 the government said this is meant to include generative AI, with no express limit to non-commercial use. It does not apply where the works were accessed unlawfully, and the paper asks whether breaking a site's terms counts as that. The government says a work made with AI is protected only if a human made it. It asks what shows enough human creativity, and who should answer for infringing output.
- **Source:** MinLaw and IPOS seek feedback on AI and Singapore's IP regime, https://www.allenandgledhill.com/sg/publication/articles/33446/minlaw-and-ipos-seek-feedback-on-ai-and-singapore-s-ip-regime. Read in full.
- **Kind:** reported. A law firm's account of the consultation paper. It is the government's reading, not a court's.
- **Current?** The consultation closed on 22 October 2026. No government response was found.
- **Find on page:** "expressly intended to apply to machine learning"

## Not covered

- Fair use rulings expected soon in the Databricks, lyrics and OpenAI cases. None was found by 28 December 2026.
- The court papers in the film cases. The MiniMax order (B11) was read only through reports, and the US Getty docket could not be opened, so the pause in B10 is second-hand.
- Brazil, and South Korea's rules on training. China, Japan, South Korea and Singapore are covered in H9 to H14, mostly through law firms and one government overview. Reports of a January 2026 Shanghai ruling on prompts and an April 2026 Chinese registration rule were not traced.
- A trustworthy total for the licensing market, and how much authors, as opposed to publishers, receive from licences.
- How often current models reproduce protected text in ordinary use. The figures found come from parties to lawsuits or from older models.
- Terms that could not be read at the source: Google's Gemini developer API, Adobe's legal pages and Midjourney's live page. Terms of xAI, Meta, Mistral and the Chinese AI companies were not looked at.
- How often today's coding agents reproduce licensed code word for word. Only GitHub's own figure for inline suggestions was found (G6).
- Whether a licence on code written wholly by AI can be enforced, if that code has no copyright. No source read says so squarely.
- Authors who left the Anthropic settlement to sue separately, and appeals from it. Both were seen only in summaries.
- An update since 2024 to the count of websites blocking crawlers.
