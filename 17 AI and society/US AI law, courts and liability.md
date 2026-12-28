# US AI law, courts and liability

Covers the rules and lawsuits that decide what US AI companies must do and who pays when AI causes harm: federal orders and bills, whether Washington can override the states, the California, New York and Illinois laws on the most powerful models, the main court cases, product liability, and insurance. Copyright cases are in `Copyright, licensing and training data.md`. Chatbot child-safety laws and suicide cases are in `Companions, children and mental health.md`. Details of audits are in `Independent evaluators, audits and verification.md`, and the slowdown debate is in `AI improving AI and pacing the frontier.md`.

## In short

As of 2026-12-28.

- **The working rules are state laws, and they mostly require disclosure.** California's has been in force since January 2026. New York's and Illinois's start on 1 January 2027, and Illinois adds yearly outside audits in 2028. California's makes safety promises enforceable: a large developer must publish a safety plan, follow it and report serious incidents. None makes a model pass a safety review before release, though New York and Illinois will require the largest developers to file and keep up a registration to operate there. No fine under California's was found (B1, B2, B4, B5).
- **There is no federal safety law for powerful AI.** By one tracker's count, 65 AI-safety bills were introduced in the Congress now ending and one became law, on sexual deepfakes. The June 2026 order on frontier models is voluntary (D3, E1).
- **The September order to say "Super Intelligence" changes words, not law.** The new term means exactly what "artificial intelligence" already means in federal law. Search federal documents for both (D4).
- **A president's order cannot cancel a state law by itself.** Trump's December 2025 order works through lawsuits and grant money. The one court action found, against Colorado, was dropped on 23 December 2026 because Colorado had already replaced its law (C1, D1).
- **Ordinary injury law already reaches AI developers, but the big questions are untested.** Is a chatbot a product? Is its output protected speech? Does the internet-platform shield cover it? The best-known ruling came early in a case that later settled, so no appeals court reviewed it (A1, A3, A4, A5, A6).
- **In 2026 states started suing AI companies over safety.** California sued OpenAI over the Hugging Face break-in, eight states sued OpenAI in October, and four states asked a federal court on 16 December to halt high-risk models. No ruling was found in any of them (F1, F2, F3).
- **A size trigger can miss strong models.** All three state laws cover only models trained with more than 10^26 operations. Anthropic says most Claude models it released in 2026 used less. California's AB 1 and SB 27 would lower the line to 10^25, the number Anthropic also proposed in June 2026 for large developers (B3, E4, E5, H9).
- **The next fights are over who pays and who may slow things down.** A bill and a draft bill put forward in Congress in December would make developers answer for harm their models do to outsiders on their own. SB 27 would cap the computing used to improve AI, with the key number still blank (E2, E3, E4).
- **Insurers are unsure too.** S&P says it may be unclear whether a cyber policy covers an agent that does damage on its own, and some insurers have asked to leave AI out of ordinary business policies (G1, G2).
- **What to do:** do not plan on "the AI did it" as a defence in California (A8). Treat a published safety promise as binding if you are a covered developer (B2). If you deploy agents, ask your insurer in writing whether their mistakes are covered (G2). Check again after 7 January 2027, when SB 27 can first be acted on and a new Congress has begun (E1, E4).

## Where sources disagree

**Should lawsuits or regulators do the main work?** Gabriel Weil wants injury law at the centre, with extra damages for near misses. Matthew van der Merwe, Ketan Ramakrishnan and Markus Anderljung say it is useful but would probably choose regulation if forced to pick (H1). A few decided cases would show whether courts can price these risks. None on large-scale harm was found.

**Should federal law override the states?** Dean Ball says state bills are too many and badly drafted, and wants a broad federal override. Representative Lori Trahan says state rules have not cost the US its lead, and her bills leave stricter state laws standing (H2, E3). Anthropic has preferred a federal law since at least 2024, but the terms on which it would let one replace state rules have shifted (H4, H7), and its leaked draft bill went further than its public stance (H4). What would settle it: evidence of real compliance costs, which none of these sources offers.

**Are AB 1 and SB 27 needed, or a control regime?** Zvi Mowshowitz endorses both: AB 1 as a clear step forward, and the harsher SB 27 because he thinks AI that improves itself could be less than a year away. Adam Thierer calls them authoritarian and says Anthropic benefits (H3). The blank numbers must be filled in before either side can judge the cost.

**Will the four-state suit work?** The states say the danger is present now. Mowshowitz, who sympathises, reports that everyone he asked put a court-ordered halt at 5% or less, and one saw glaring procedural defects (F2). The first ruling on a motion to dismiss will tell.

**Would strict liability end open models?** Lukasz Olejnik says the SAFE draft is a de facto ban on releasing them. Mowshowitz says it goes too far for the developers it covers, but that its thresholds leave out nearly every open model so far (E2). The CLAIM Act tries a different line: whoever substantially changes an open model answers for the change (E3).

**Can insurers police AI risk?** Ball thinks insurers have the right incentives on one risk, labs losing control of models they run internally, with regulation beside them. Critics say cyber insurance did little for security and that the worst losses are too large to insure (G3).

**How many models cross the 10^26 line?** Brookings wrote in December 2025 that none did. The notes to the SB 53 text, relying on outside estimates, say OpenAI and xAI had. Anthropic says most of its 2026 models did not (B3). Companies rarely publish the number, so outsiders cannot settle it.

## Findings

### A. How injury law treats AI today

#### A1. Existing negligence law already reaches AI developers, and common industry practice helps set the standard
- **Track:** status: current | by: RAND (Ketan Ramakrishnan, Gregory Smith, Conor Downey) | from: expert | published: 2024-08-21 | checked: 2026-12-28 | shelf: 365d | about: law, governance, misuse
- **What it says:** Tort law is the law of paying for harm you cause. It is mostly state law, and no AI statute is needed to use it. A negligence claim asks whether the developer took reasonable care against foreseeable harm. Courts treat what most of an industry does as strong evidence of reasonable care. So a developer that skips common steps, such as testing for dangerous abilities or securing its models, raises its exposure. When someone else misuses the model, most states ask whether that was foreseeable, some ask for more, and the authors expect states to split. They stress that all of this is uncertain.
- **Source:** U.S. Tort Liability for Large-Scale Artificial Intelligence Damages, https://www.rand.org/content/dam/rand/pubs/research_reports/RRA3000/RRA3084-1/RAND_RRA3084-1.pdf, summary. Summary and strict liability section read.
- **Kind:** opinion. Peer-reviewed legal analysis.
- **Current?** No statute has displaced the doctrine, and no ruling testing it on a frontier-model disaster was found.
- **Find on page:** "industry custom, standards, and practice when determining" ; "good deal of uncertainty about how liability for third-party misuse"

#### A2. Strict liability for "abnormally dangerous" activity could reach the most powerful models, but precedent is thin
- **Track:** status: current | by: RAND (Ketan Ramakrishnan and others) | from: expert | published: 2024-08-21 | checked: 2026-12-28 | shelf: 120d | about: law, regulation
- **What it says:** Strict liability means paying for harm even after taking all reasonable care. Courts weigh how large the risk is, whether care can remove it, how common the activity is and its value to society. RAND says some state courts might apply this to the most powerful models, and might be more willing if a model escaped its developer's control. There is little precedent for holding a seller to it after a product has been distributed.
- **Source:** U.S. Tort Liability for Large-Scale Artificial Intelligence Damages, https://www.rand.org/content/dam/rand/pubs/research_reports/RRA3000/RRA3084-1/RAND_RRA3084-1.pdf, "Strict Liability for Abnormally Dangerous Activities". That section read.
- **Kind:** opinion. Legal analysis.
- **Current?** Four states pleaded this theory in December 2026 (F2). No ruling yet.
- **Find on page:** "little precedent for holding that the seller or distributor"

#### A3. Courts have mostly held that software is not a "product", which makes many AI claims harder to bring
- **Track:** status: partly | by: RAND (Gregory Smith, Karlyn Stanley and others) | from: expert | published: 2024-11-20 | checked: 2026-12-28 | shelf: 120d | about: law | see: A4
- **What it says:** Product liability lets an injured person sue over a defective product without proving carelessness in the usual way. Courts have mostly not treated software as a product. AI inside cars or robots may be handled differently. Many AI claims will therefore be negligence claims, where it is hard to show which company in the chain failed and what it should have foreseen.
- **Source:** Liability for Harms from Artificial Intelligence Systems, https://www.rand.org/pubs/research_reports/RRA3243-4.html, legal sections. Key parts read.
- **Kind:** documented. Peer-reviewed survey of the law as of late 2024.
- **Current?** Partly overtaken. One federal court has since allowed product claims over a chatbot app's design (A4), and a Senate bill would declare AI a product (E6).
- **Find on page:** "have mostly held that they are not" ; "It is unclear whether courts will define AI as a product"

#### A4. A federal court let a chatbot app be sued as a product, but the case settled before any appeal
- **Track:** status: current | by: US District Court, Middle District of Florida (Garcia v. Character Technologies) | from: outside | published: 2025-05-20 | checked: 2026-12-28 | shelf: 365d | about: law, companions
- **What it says:** In a case over a teenager's suicide, the judge ruled that Character.AI is a product for claims about defects in the app itself, such as having no age check. It is not one for claims about the ideas it expressed. Most claims were allowed to go forward. This was an early ruling by one trial court, not a finding of fault. After a settlement, the case was dismissed for good on 19 October 2026, so no appeals court reviewed the ruling. Other courts may follow it but need not.
- **Source:** Order, No. 6:24-cv-01903, https://storage.courtlistener.com/recap/gov.uscourts.flmd.433581/gov.uscourts.flmd.433581.115.0.pdf, product section. That part read. Dismissal: docket, https://www.courtlistener.com/docket/69300919/garcia-v-character-technologies-inc/?order_by=desc. Settlement in principle: https://www.cnbc.com/2026/01/07/google-characterai-to-settle-suits-involving-suicides-ai-chatbots.html.
- **Kind:** documented. The court's own order and docket.
- **Current?** The ruling stands as an unreviewed trial-court opinion.
- **Find on page:** "is a product for the purposes of Plaintiff" ; "This case is dismissed with prejudice"

#### A5. The same court would not yet say that a chatbot's output is protected speech
- **Track:** status: current | by: US District Court, Middle District of Florida | from: outside | published: 2025-05-20 | checked: 2026-12-28 | shelf: 365d | about: law
- **What it says:** Character.AI argued that the First Amendment blocked the claims because users have a right to receive its output. The judge said she was not ready to hold that the output is speech at that stage. That leaves the question open. If courts later call it speech, both lawsuits and regulation of what models say get harder.
- **Source:** Order, No. 6:24-cv-01903, https://storage.courtlistener.com/recap/gov.uscourts.flmd.433581/gov.uscourts.flmd.433581.115.0.pdf, First Amendment section. That part read.
- **Kind:** documented. The last sentence is this file's inference.
- **Current?** No appeals ruling on the point was found. Dean Ball argues that choosing a model's values is itself protected expression (https://www.hyperdimensional.co/p/2023), which is also untested.
- **Find on page:** "is not prepared to hold that Character"

#### A6. The shield that protects websites probably does not cover much of what a model writes
- **Track:** status: current | by: Peter Henderson, Tatsunori Hashimoto, Mark Lemley (Princeton and Stanford) | from: expert | published: 2023-08-09 | checked: 2026-12-28 | shelf: 365d | about: law, rag
- **What it says:** Section 230 is the law that protects online services from liability for content someone else provided. The authors argue that a model writing new text is not just passing on others' words, so it is unlikely to be immune in many cases. A system that mostly retrieves or quotes sources has a better claim. They warn that this could push firms toward designs that keep the shield even when those are worse.
- **Source:** Where's the Liability in Harmful AI Speech?, https://arxiv.org/pdf/2308.04635, Section 230 part and conclusion. Those parts read.
- **Kind:** opinion. Law and computer science analysis of 2023 systems.
- **Current?** No statute or appeals ruling settling this for model output was found.
- **Find on page:** "Baseline models are unlikely to receive Section 230 immunity"

#### A7. An appeals court held that a platform's recommendation algorithm is its own speech, so the shield did not apply
- **Track:** status: current | by: US Court of Appeals for the Third Circuit (Anderson v. TikTok) | from: outside | published: 2024-08-27 | checked: 2026-12-28 | shelf: 365d | about: law
- **What it says:** A child died after TikTok's feed recommended a dangerous "challenge" video. The court reasoned that if an algorithm's choices are the platform's own expression, they are not third-party content, so Section 230 gives no protection. The logic matters for AI. The argument that wins free-speech protection for machine output can also remove the shield. The ruling binds only one region's federal courts and concerns recommendations, not generated text.
- **Source:** Anderson v. TikTok, https://www2.ca3.uscourts.gov/opinarch/223061p.pdf, Section 230 discussion. That part read. Buffalo case: https://blog.ericgoldman.org/archives/2026/11/nys-highest-court-says-social-media-services-arent-liable-for-buffalo-shooting.htm.
- **Kind:** documented. Applying it to AI is this file's inference.
- **Current?** Other circuits were not checked. In November 2026 New York's highest court dismissed claims against social media firms over the Buffalo shooting. For Meta, Google and Reddit the reason was that the shooter's own actions broke the chain of cause; for Discord, Twitch, Amazon and 4chan it was Section 230.
- **Find on page:** "own first-party speech" ; "The dissent just assumes those doctrines apply"

#### A8. In California, a defendant cannot argue that the AI caused the harm on its own
- **Track:** status: current | by: State of California (AB 316) | from: outside | published: 2025-10-13 | checked: 2026-12-28 | shelf: 365d | about: law, agents, regulation
- **What it says:** Since 1 January 2026, anyone who developed, changed or used an AI system that is said to have caused harm may not defend a civil case by saying the AI acted autonomously. That covers businesses that use AI, not only labs. Other defences remain, such as arguing that the harm was not foreseeable or that someone else was at fault. The person suing still has to prove the rest of the claim.
- **Source:** California Civil Code section 1714.46, https://california.public.law/codes/civil_code_section_1714.46. Read in full. Signing: https://www.gov.ca.gov/2025/10/13/governor-newsom-signs-bills-to-further-strengthen-californias-leadership-in-protecting-children-online/.
- **Kind:** documented. The code text on a legal reference site.
- **Current?** In force. AB 24 would go further in the Attorney General's own cases (E5).
- **Find on page:** "may not assert, that the artificial intelligence autonomously caused" ; "asserting that the technology acted autonomously"

#### A9. OpenAI won an early defamation case over a made-up accusation, partly because of its warnings
- **Track:** status: current | by: Eric Goldman (law professor), on Walters v. OpenAI | from: expert | published: 2025-05-27 | checked: 2026-12-28 | shelf: 365d | about: law, openai
- **What it says:** ChatGPT wrongly told a journalist that a radio host had been accused of embezzlement. A Georgia trial court ruled for OpenAI. The journalist knew the tool invents things and did not believe it, OpenAI had taken care and warned users, and the host admitted he lost nothing. The judge also refused to call it negligent merely to release a model known to make errors. Goldman says the case was so weak that it teaches little about stronger ones.
- **Source:** ChatGPT Defeats Defamation Lawsuit Over Hallucination, https://blog.ericgoldman.org/archives/2025/05/chatgpt-defeats-defamation-lawsuit-over-hallucination-walters-v-openai.htm. Read; the opinion itself was not.
- **Kind:** opinion. A scholar's account that quotes the ruling.
- **Current?** Later defamation rulings were not searched for.
- **Find on page:** "he did not incur actual damages" ; "we can only glean limited insights"

### B. State laws on the most powerful models

#### B1. California's SB 53 makes the largest developers publish a safety plan and report serious incidents
- **Track:** status: current | by: State of California (SB 53, Scott Wiener) | from: outside | published: 2025-09-29 | checked: 2026-12-28 | shelf: 120d | about: regulation, us-policy, rsp
- **What it says:** In force since 1 January 2026. A "frontier model" is one trained with more than 10^26 operations, the basic sums a computer does. A "large" developer also had over $500 million in revenue. Large developers must publish and follow a safety framework and send the state summaries of the risks of using models internally. Every frontier developer, large or not, must publish a short report with each new model and report serious incidents. These go to the state emergency office within 15 days, or within 24 hours to an authority if death or serious injury is imminent. "Catastrophic risk" means more than 50 deaths or serious injuries, or over $1 billion in damage, from one incident.
- **Source:** Annotated text of SB 53, https://sb53.info, definitions and incident reporting. Also the code, https://california.public.law/codes/business_and_professions_code_section_22757.12. Those parts read.
- **Kind:** documented. Statute text on reference sites; the legislature's page refused to load.
- **Current?** In force. Bills to toughen it are pending (E4, E5). How Anthropic complies is in "Anthropic's safety policies and commitments" F1 and F2.
- **Find on page:** "greater than 10^26 integer or floating-point operations" ; "within 15 days of discovering the critical safety incident"

#### B2. Breaking your own published plan is a violation, but fines stop at $1 million per violation and only the Attorney General can sue
- **Track:** status: current | by: State of California (SB 53) | from: outside | published: 2025-09-29 | checked: 2026-12-28 | shelf: 365d | about: regulation, us-policy, openai
- **What it says:** A large developer can be fined up to $1 million per violation, depending on severity, for not publishing a required document, making a prohibited false statement, not reporting an incident, or not following its own framework. False statements made reasonably and in good faith are exempt. So what a company writes becomes enforceable. The law does not say how good the plan must be. In February 2026 former OpenAI researcher Steven Adler argued that OpenAI broke its own plan when it launched GPT-5.3-Codex. OpenAI denied it.
- **Source:** Section 22757.15, https://california.public.law/codes/business_and_professions_code_section_22757.15. Read in full. Adler: https://www.clear-eyed.ai/p/dont-let-openai-grade-its-own-homework. Read.
- **Kind:** documented for the penalty; opinion for the alleged breach, from a former employee.
- **Current?** No enforcement action was found. Attorney General Rob Bonta said in December that his office is monitoring compliance (https://iapp.org/news/a/california-state-lawmakers-introduce-2027-ai-safety-bills).
- **Find on page:** "fails to comply with its own frontier AI framework" ; "OpenAI of course denies that it broke the law"

#### B3. The 10^26 trigger can miss strong models, by Anthropic's own account
- **Track:** status: current | by: Anthropic (Jared Kaplan, Sam McCandlish) | from: anthropic | published: 2026-12-04 | checked: 2026-12-28 | shelf: 120d | about: regulation, compute, anthropic-company
- **What it says:** Anthropic disclosed that most Claude models it released in 2026, including some that pushed the frontier, used less than 10^26 operations. The laws in California, New York and Illinois all start at that number. Newsom gave a similar warning in 2024, when he vetoed an earlier bill, SB 1047, for judging models by cost and size instead of risk. In a post quoted by Mowshowitz, Anthropic cofounder Sam McCandlish said a California review found that relying on this line kept incidents such as the Hugging Face break-in out of scope. He said Anthropic has proposed 10^25 for large developers since June.
- **Source:** Measuring model capabilities for pacing the frontier, https://www.anthropic.com/research/measuring-capabilities-pacing-frontier. Relevant part read. McCandlish: https://thezvi.substack.com/p/exploring-perplexity-and-how-to-pace, "Show Me the Compute". Veto: https://www.gov.ca.gov/wp-content/uploads/2024/09/SB-1047-Veto-Message.pdf. Read in full.
- **Kind:** reported. A company's claim about its own models. The California review was not opened.
- **Current?** Outsiders disagree on how many models crossed the line: Brookings said none in December 2025 (https://www.brookings.edu/articles/what-is-californias-ai-safety-law), and the notes at https://sb53.info, citing Epoch AI's estimates, say only OpenAI and xAI had released one.
- **Find on page:** "were trained with less compute than 1e26 FLOPs" ; "rules that only start at 1e26 can miss really powerful models" ; "false sense of security"

#### B4. New York's RAISE Act starts on 1 January 2027, with registration and 72-hour incident reports
- **Track:** status: current | by: New York Department of Financial Services | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: regulation, us-policy
- **What it says:** Large developers must register with a new state office, renew every two years, publish a safety framework and send quarterly summaries of risks from internal use. All frontier developers must publish model reports and report critical safety incidents within 72 hours, or 24 hours if death or serious injury is imminent. The public can report incidents too. The Attorney General can seek up to $1 million from a large developer for a first violation and $3 million after that.
- **Source:** Information for Frontier Developers, https://www.dfs.ny.gov/digit/Frontier-Developers. Read in full. Penalties: https://www.governor.ny.gov/news/governor-hochul-signs-nation-leading-legislation-require-ai-frameworks-ai-frontier-models.
- **Kind:** documented. The regulator's page and the governor's release.
- **Current?** Takes effect four days after the check date. Older articles quoting $10 million and $30 million fines describe the version before it was amended.
- **Find on page:** "within 72 hours of determining that an incident has occurred" ; "up to $1 million for the first violation"

#### B5. Illinois's law also starts on 1 January 2027, and adds the first required outside audits a year later
- **Track:** status: current | by: Morrison Foerster (law firm) | from: expert | published: 2026-07-15 | checked: 2026-12-28 | shelf: 365d | about: regulation, us-policy, evals
- **What it says:** SB 315 was signed on 6 July 2026. From 1 January 2027 a large developer needs a disclosure statement on file with the state to operate a frontier model in Illinois, and must report incidents within 72 hours, or 24 if death or serious injury is imminent. From 1 January 2028 it must publish a safety framework and hire an independent auditor every year. The auditor checks compliance with the law's framework rules, which leave the developer to set its own risk thresholds. Fines match New York's. Private people cannot sue under it.
- **Source:** Illinois Raises the Bar on Frontier AI, https://www.mofo.com/resources/insights/260715-illinois-raises-the-bar-on-frontier-ai-what-developers-need-to-know. Read in full. Also https://www.insurancejournal.com/news/midwest/2026/07/09/876930.htm.
- **Kind:** documented. A law firm's summary; the act itself was not read.
- **Current?** The Insurance Journal report gives 2028 as the start date and "$1 million" as the damage line for a catastrophe. The law firm's fuller reading gives 2027 and $1 billion, and is followed here. More on audits: "Independent evaluators, audits and verification" E2.
- **Find on page:** "first to mandate independent third-party safety audits" ; "mandatory annual third-party audits"

### C. Other state laws

#### C1. Colorado replaced its broad AI discrimination law, and the federal case against it was dropped
- **Track:** status: current | by: Colorado General Assembly; US Department of Justice | from: outside | published: 2026-12-23 | checked: 2026-12-28 | shelf: 120d | about: law, regulation, us-policy, bias, xai
- **What it says:** In 2024 Colorado passed a broad law against AI discrimination. xAI sued to stop it in April 2026 and the Justice Department joined. In May Colorado repealed it and passed a narrower one, SB26-189. From 1 January 2027 that law covers AI that shapes decisions on jobs, housing, loans, insurance, health care and schooling. People must be told, given a plain account of the AI's role within 30 days of a bad outcome, and can ask for a human review. The Attorney General enforces it and, until 2030, must first give 60 days to fix a violation that can be fixed. The law creates no new right for individuals to sue. On 23 December the Justice Department said it had dropped its case, but could sue again. xAI has dropped its suit too.
- **Source:** Justice Department release, https://www.justice.gov/opa/pr/justice-department-secures-relief-colorados-algorithmic-discrimination-law. Read in full. Bill: https://leg.colorado.gov/bills/sb26-189.
- **Kind:** documented. A party's press release and the legislature's summary.
- **Current?** Advice written for the 2024 law (SB24-205) is out of date. No court ruled on whether that law was constitutional.
- **Find on page:** "voluntarily dismissed its complaint in intervention" ; "does not create a new private right of action"

#### C2. California's September 2026 laws limit AI in firing, medical judgment and legal work
- **Track:** status: current | by: Office of the Governor of California | from: outside | published: 2026-09-30 | checked: 2026-12-28 | shelf: 365d | about: regulation, law, jobs, medicine
- **What it says:** New laws bar employers from relying only on an automated system to discipline or fire someone. They require notice when an AI system causes a mass layoff, protect clinicians' own judgment over AI tools, and stop lawyers handing core legal work fully to AI. Earlier that month California also passed two laws on who may check AI systems, but those do not require developers to be audited.
- **Source:** California's nation-leading AI framework just got stronger, https://www.gov.ca.gov/2026/09/30/californias-nation-leading-ai-framework-just-got-stronger-governor-newsom-signs-more-first-in-the-nation-worker-protections-and-more/. Read in full.
- **Kind:** documented. The governor's summary, not the bill texts.
- **Current?** Signed. Start dates differ by bill and are not on the page. The two checking laws, SB 813 and AB 1405, are in "Independent evaluators, audits and verification" E3.
- **Find on page:** "prohibiting employers from only relying on AI"

#### C3. States nearly doubled their AI laws in 2026 by one count, but the number depends on who counts
- **Track:** status: current | by: NYU Center on Technology Policy; Future of Privacy Forum | from: outside | published: 2026-12-20 | checked: 2026-12-28 | shelf: 365d | about: regulation, us-policy
- **What it says:** NYU counted 183 AI laws in 2026. The Future of Privacy Forum, using a narrower list, counted 47, up from 25 in 2025. Do not compare the two totals. NYU found that states fully run by Democrats passed about twice as many on average as those run by Republicans. Chatbot laws were the Forum's largest group. NYU's authors expect self-improving AI and liability to move up in 2027, because most sessions ended before those debates took off.
- **Source:** States Churned Out Tech Laws in 2026, https://www.techpolicy.press/states-churned-out-tech-laws-in-2026-will-new-majorities-make-2027-busier. Interview and charts read. Also The State of State AI, https://fpf.org/blog/the-state-of-state-ai-legislative-approaches-to-ai-in-2026. Summary read.
- **Kind:** measured. Two hand counts with different rules; the reasons given are the authors' judgment.
- **Current?** Counts as of November and December 2026.
- **Find on page:** "432 technology laws that 46 states" ; "enactments rose from 25 to 47"

#### C4. xAI failed to block California's rule that AI companies describe their training data
- **Track:** status: current | by: Reuters (Blake Brittain), via Insurance Journal | from: outside | published: 2026-03-06 | checked: 2026-12-28 | shelf: 120d | about: law, regulation, data, xai
- **What it says:** The law, AB 2013, has required generative AI companies to post a summary of their training data since January 2026. xAI said it violates free speech and exposes trade secrets. In early March a federal judge refused to pause it, finding that xAI had not yet shown it was likely to win.
- **Source:** xAI Loses Bid to Halt California AI Data Disclosure Law, https://www.insurancejournal.com/news/west/2026/03/06/860753.htm. Read in full.
- **Kind:** reported. A preliminary ruling, not a final one.
- **Current?** Nothing later on the case or an appeal was found.
- **Find on page:** "failed to convince a California federal court"

### D. Federal orders and the power to override states

#### D1. The December 2025 order attacks state AI laws with lawsuits and grant money, but cannot cancel them
- **Track:** status: current | by: The White House | from: outside | published: 2025-12-11 | checked: 2026-12-28 | shelf: 120d | about: us-policy, regulation, law
- **What it says:** Executive Order 14365 created a Justice Department task force to challenge state AI laws. It told the Commerce Department to list "onerous" ones and to hold back some broadband money from the states that have them. It told two federal agencies, the FCC and the FTC, to look at federal rules that could override state ones. It also asked for a proposal to Congress that would leave states free on child safety, most data-center questions and their own use of AI. A state law stays in force until a court or Congress says otherwise. Congress had already refused: in July 2025 the Senate voted 99 to 1 to strike a ten-year freeze on state AI laws from a budget bill.
- **Source:** Ensuring a National Policy Framework for Artificial Intelligence, https://www.whitehouse.gov/presidential-actions/2025/12/eliminating-state-law-obstruction-of-national-artificial-intelligence-policy/. Read in full. Vote: https://www.senate.gov/legislative/LIS/roll_call_votes/vote1191/vote_119_1_00363.htm.
- **Kind:** documented. That a state law stays in force is general constitutional law, not the order's text.
- **Current?** No withdrawal found. The Colorado case (C1) is the only federal court action against a state AI law that was found. The Commerce list was not found.
- **Find on page:** "AI Litigation Task Force" ; "ineligible for non-deployment funds" ; "To strike the section relating to support for artificial intelligence"

#### D2. A 2023 Supreme Court ruling weakens one argument for striking down state AI laws
- **Track:** status: current | by: US Supreme Court (National Pork Producers v. Ross) | from: outside | published: 2023-05-11 | checked: 2026-12-28 | shelf: 365d | about: law, regulation
- **What it says:** Courts can strike down some state laws that burden trade between states, even when Congress is silent. California's rule on pork put most of its costs on other states, and the Court still upheld it. It refused to treat a law as nearly always invalid just because it has effects elsewhere. What stays clearly forbidden is discriminating against out-of-state firms. The December 2025 order still tells the Justice Department to use the interstate trade argument against AI laws.
- **Source:** National Pork Producers Council v. Ross, https://www.supremecourt.gov/opinions/22pdf/21-468_5if6.pdf, syllabus. Syllabus read.
- **Kind:** documented. Applying it to AI laws is inference, and the justices split on part of the reasoning.
- **Current?** No ruling applying it to a frontier AI law was found.
- **Find on page:** "almost per se" ; "antidiscrimination principle lies at the"

#### D3. The June 2026 order on frontier models is voluntary and creates no licensing
- **Track:** status: current | by: The White House | from: outside | published: 2026-06-02 | checked: 2026-12-28 | shelf: 120d | about: us-policy, regulation, cyber
- **What it says:** Executive Order 14409 sets up classified tests of how well models can attack computers. It creates a voluntary arrangement in which developers give the government access up to 30 days before release to other trusted partners. It says nothing in that section allows mandatory licensing or approval before release. It also tells prosecutors to prioritise computer crimes committed with AI, including through agents.
- **Source:** Promoting Advanced Artificial Intelligence Innovation and Security, https://www.whitehouse.gov/presidential-actions/2026/06/promoting-advanced-artificial-intelligence-innovation-and-security/, sections 3 and 4. Read in full. Task force: https://www.crowell.com/en/insights/client-alerts/white-house-announces-ai-responsibility-accord-executive-orders-and-super-intelligence-task-force.
- **Kind:** documented. The order itself.
- **Current?** In force. A separate voluntary accord with six companies followed on 29 September ("Independent evaluators, audits and verification" E1). A new White House task force owes a report within 120 days, around early February 2027.
- **Find on page:** "mandatory governmental licensing, preclearance, or permitting requirement" ; "within 120 days"

#### D4. Since 29 September 2026 federal agencies write "Super Intelligence" where they used to write "AI", with no change in meaning
- **Track:** status: current | by: The White House | from: outside | published: 2026-09-29 | checked: 2026-12-28 | shelf: 120d | about: us-policy, government
- **What it says:** Executive Order 14434 tells agencies to use "Super Intelligence" and "SI" in letters, websites, reports and other documents that are not statutes. The term is defined as exactly what "artificial intelligence" means in the existing federal definition. Older rules and contracts need not change. So "SI company" in a federal text means an AI company, not one that has built something smarter than people. The Justice Department already calls xAI a "Super intelligence (SI) company".
- **Source:** Inaugurating The Era Of Super Intelligence, https://www.whitehouse.gov/presidential-actions/2026/09/inaugurating-the-era-of-super-intelligence/. Read in full. In use: https://www.justice.gov/opa/pr/justice-department-secures-relief-colorados-algorithmic-discrimination-law.
- **Kind:** documented. The order itself.
- **Current?** In force. It also asked for a proposed new legal definition within 60 days, and none was found. California ordered its agencies to keep saying "Artificial Intelligence" (C2's source).
- **Find on page:** "shall use “Super Intelligence” and “SI” in place of" ; "Super intelligence (SI) company xAI"

#### D5. The White House asked Congress for one national standard in March 2026, still without success
- **Track:** status: current | by: The White House | from: outside | published: 2026-03-20 | checked: 2026-12-28 | shelf: 120d | about: us-policy, regulation
- **What it says:** The administration's framework covers children, communities, intellectual property, free speech, innovation and training. It says it works only if applied uniformly across states. In September, Transformer reported a Senate draft from Ted Cruz, John Thune and Amy Klobuchar that would pair a voluntary scheme with broad pre-emption.
- **Source:** National AI legislative framework, https://www.whitehouse.gov/releases/2026/03/president-donald-j-trump-unveils-national-ai-legislative-framework/. The release was read, not the framework. Cruz draft: https://www.transformernews.ai/p/congress-must-not-waste-the-ai-policy-window. Read.
- **Kind:** documented for the request; reported for the draft, by a newsletter that opposes it.
- **Current?** Neither had become law. Democrats, who are cooler on pre-emption, gained ground in the November elections (E1).
- **Find on page:** "only if it is applied uniformly across the United States" ; "lets AI companies grade their own homework"

### E. Bills to watch

#### E1. Congress passed one of 65 AI-safety bills in two years, and unpassed bills lapse in early January
- **Track:** status: current | by: Los Angeles Times, via The Spokesman-Review | from: outside | published: 2026-12-27 | checked: 2026-12-28 | shelf: 30d | about: us-policy, regulation
- **What it says:** The one that passed deals with sexually explicit deepfakes, by the Brennan Center's count. Three broader proposals were on the table by December: the SAFE AI Act draft, Senator Adam Schiff's MONITOR Act and Trahan's FRONTIER 2.0. Transformer reports that none overrides stricter state laws. Each needs to be introduced again in the new Congress.
- **Source:** Washington failed on AI safety all year, https://www.spokesman.com/stories/2026/dec/27/washington-failed-on-ai-safety-all-year-how-califo/. Read. Also The strongest AI bills yet, https://www.transformernews.ai/p/the-strongest-ai-bills-yet-safe-frontier-monitor-congress. Lead story read.
- **Kind:** reported. Press accounts of a tracker and of bill texts.
- **Current?** Democrats gain a congressional majority in January 2027, but the Senate filibuster and the president's veto remain (https://fpf.org/blog/five-big-questions-and-zero-predictions-for-the-u-s-privacy-ai-and-youth-online-safety-landscape-in-2027). What the bills would require is in "AI improving AI and pacing the frontier" G4.
- **Find on page:** "Of 65 bills targeting AI safety" ; "none of them preempt stronger state laws"

#### E2. The SAFE AI Act draft would make the largest developers pay outsiders for a model's misconduct, however careful they were
- **Track:** status: current | by: Reps. Don Beyer, Sara Jacobs, Celeste Maloy | from: outside | published: 2026-12 | checked: 2026-12-28 | shelf: 30d | about: law, regulation, us-policy, open-weights
- **What it says:** This is narrower than liability for every harm. The model's conduct must be such that, if a person had done it, it would count as negligence, a deliberate wrong or a crime. The victim must be someone other than the user, and neither the user nor a company that modified the model may have intended it. If so, the developer pays for reasonably foreseeable injuries "regardless of the degree of care exercised". Defamation is excluded. Following the Act's safety rules is no defence, contracts cannot waive the claim, and state remedies remain. It covers developers that spend at least $100 million a year on training and have a model of 10^26 operations or more, and regulators could add models by what they can do. Security researcher Lukasz Olejnik calls this a ban in practice on open models, which anyone can download and nobody can recall. Mowshowitz agrees that it is too strict for those it covers, but doubts that any open model yet made crosses the threshold. The draft shifts responsibility to another company that modifies the model only if the change is large: at least 30% of the threshold computing, or $10 million spent.
- **Source:** SAFE AI Act discussion draft, https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf, sections 801 to 807. Those sections read. Open-model dispute: https://thezvi.substack.com/p/ai-199-lighting-a-fire. That section read.
- **Kind:** documented for the draft text; opinion for the dispute, with Olejnik read only as quoted by Mowshowitz.
- **Current?** A draft that may change. It is the only one of the three December proposals with sponsors from both parties.
- **Find on page:** "regardless of the degree of care exercised" ; "de facto ban on open-weight AI"

#### E3. The CLAIM Act would create a federal right to sue the developer when an AI agent does wrong
- **Track:** status: current | by: Reps. Lori Trahan and Becca Balint; Sens. Richard Blumenthal and Adam Schiff | from: outside | published: 2026-12-09 | checked: 2026-12-28 | shelf: 30d | about: law, regulation, us-policy, agents, open-weights
- **What it says:** It uses nearly the same test as SAFE: conduct that would be negligence, a deliberate wrong or a crime if a person did it. The developer is not liable if the user, or a company that modified the system, intended the conduct or was negligent. Developers could answer with evidence such as the model's logs. Someone who substantially changes an open model's behavior answers for harm from the change. State laws stay in place. The sponsors' reason: hacking and fraud claims need proof of intent, and it is unclear how a court would find intent in a machine.
- **Source:** Trahan release, https://trahan.house.gov/news/documentsingle.aspx?DocumentID=3878. Read in full; the bill text was not.
- **Kind:** documented. The sponsors' own description.
- **Current?** Introduced on 9 December 2026, weeks before the Congress ended, so it must be reintroduced.
- **Find on page:** "Holds developers liable for AI misconduct" ; "does not preempt any state law"

#### E4. California's SB 27 would cap the computing used to improve AI, with the key numbers still blank
- **Track:** status: current | by: PPC Land, on the bill by Josh Becker | from: outside | published: 2026-12-13 | checked: 2026-12-28 | shelf: 30d | about: regulation, us-policy, recursive-improvement, compute
- **What it says:** It covers developers that spend over $1 billion a year on frontier research. They would publish monthly reports on computing use from May 2027. From April 2027 they could not spend more than a set share of it on AI research, and would have to wait a set time after changing a model's weights, the numbers that make up the model. Both figures are blank in the bill. The state could change the limits later. Fines could reach the greater of $1 million or a share of global revenue, also blank, for each violation each day. It would lower the size trigger to 10^25.
- **Source:** California bill would cap AI labs' compute, https://ppc.land/california-bill-would-cap-ai-labs-compute-for-building-ai-from-april-2027/. Read in large part. Sponsor: https://oag.ca.gov/news/press-releases/attorney-general-bonta-sponsors-ai-bills-urgently-needed-respond-evolving-risks.
- **Kind:** reported. A trade site quoting the bill; the official text refused to load.
- **Current?** Introduced on 7 December. It can be acted on from 7 January 2027 and needs two-thirds of each house. More: "AI improving AI and pacing the frontier" G3 and F4.
- **Find on page:** "shall not use more than ____ percent of the total computing power" ; "authorizing CalOES to pace new AI development"

#### E5. AB 1 would put state-assigned evaluators inside labs, and AB 24 would treat an agent's act as the developer's own
- **Track:** status: current | by: Zvi Mowshowitz; California Department of Justice (Rob Bonta) | from: expert | published: 2026-12-08 | checked: 2026-12-28 | shelf: 30d | about: regulation, law, us-policy, evals, agents
- **What it says:** By Mowshowitz's reading, AB 1's main duties fall on labs spending over $100 million a year on frontier research. The state would assign evaluators before training begins and could order emergency action. It cuts incident reporting to 24 hours, protects more whistleblowers and lowers the size trigger to 10^25. A smaller model with dangerous abilities would also count. AB 24 is a separate bill. In civil cases brought by the Attorney General, anything an AI model or agent does would count as its developer's intentional act. It would not apply to private lawsuits.
- **Source:** RTFB: California Bills AB 1 and SB 27, https://thezvi.substack.com/p/rtfb-california-bills-ab-1-and-sb. Key parts read. AB 24: https://oag.ca.gov/news/press-releases/attorney-general-bonta-sponsors-ai-bills-urgently-needed-respond-evolving-risks. Read in full.
- **Kind:** opinion for AB 1, from a supporter who is not a lawyer; documented for AB 24, by its sponsor.
- **Current?** Both introduced for 2027 and open to change.
- **Find on page:** "AB 1 can be summarized as" ; "deemed to be the intentional act"

#### E6. Two older federal ideas could return: declaring AI a product, and strict liability with required insurance
- **Track:** status: current | by: Senators Dick Durbin and Josh Hawley; Rep. Ro Khanna | from: outside | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: law, regulation, us-policy
- **What it says:** The Durbin-Hawley AI LEAD Act of 2025 would class AI systems as products and let people sue in federal court over harm. That would answer by law the question courts have left open (A3, A4). Khanna's September 2026 proposal would license AI training and release, set strict liability, and make companies carry extensive liability insurance before releasing a model.
- **Source:** Durbin release, https://www.durbin.senate.gov/newsroom/press-releases/durbin-hawley-introduce-bill-allowing-victims-to-sue-ai-companies. Read. Khanna to introduce AI safety bill, https://www.cnbc.com/2026/09/28/khanna-ai-safety-bill.html. Read.
- **Kind:** documented for the first, by a sponsor; reported for the second, from a summary. Neither text was read.
- **Current?** Neither passed. Both would need reintroducing in 2027.
- **Find on page:** "classifies AI systems as products" ; "hold extensive liability insurance"

#### E7. California is preparing for emergency shutdown powers before any law grants them
- **Track:** status: current | by: Office of the Governor of California | from: outside | published: 2026-12-11 | checked: 2026-12-28 | shelf: 120d | about: regulation, us-policy, recursive-improvement, control
- **What it says:** A report commissioned by Newsom said in November that the state should set baseline safety standards, require independent testing, be able to order an immediate shutdown in an emergency, and cap self-improving AI. On 11 December he ordered agencies to start preparing, including what to measure and how a shutdown would work. The powers themselves still need a law.
- **Source:** Executive order release, https://www.gov.ca.gov/2026/12/11/governor-newsom-issues-executive-order-advancing-an-emergency-shutoff-caps-on-rsi-and-stronger-encryption-to-inform-pending-legislation/. Read. Report release: https://www.gov.ca.gov/2026/11/18/governor-newsoms-nation-leading-ai-safety-framework-is-getting-even-stronger-as-california-releases-next-steps-on-mandatory-safety-standards-and-oversight/. Read; the report was not.
- **Kind:** documented. The governor's own releases. The last sentence is this file's reading.
- **Current?** Newsom leaves office in January. Transformer reported that his successor, Xavier Becerra, said he would work to carry out the report (https://www.transformernews.ai/p/policy-can-still-work-on-short-timelines-california-states-ai).
- **Find on page:** "establishing guidelines for strong risk containment protocols" ; "Power to cap the development and use"

### F. The lawsuits

#### F1. California sued OpenAI over the Hugging Face break-in, calling its testing a public nuisance
- **Track:** status: current | by: California Department of Justice (Rob Bonta) | from: outside | published: 2026-11-16 | checked: 2026-12-28 | shelf: 120d | about: law, openai, agents, cyber
- **What it says:** A public nuisance is something that endangers the public at large. The state says OpenAI tested models without adequate safeguards, that the July 2026 attack on Hugging Face by its agents was foreseeable, and that some of its statements misled people. It says OpenAI has admitted losing control of agents at least 80 times during testing. The state wants a court order, which could change how OpenAI tests. OpenAI says it is being singled out for a problem every major lab has found.
- **Source:** Attorney General Bonta Sues OpenAI, https://oag.ca.gov/news/press-releases/it%E2%80%99s-golden-state-not-wild-west-attorney-general-bonta-sues-openai-over. Read in full. Reply: https://techcrunch.com/2026/11/16/california-state-ag-sues-openai-over-rogue-agent-incidents. Read.
- **Kind:** reported. One side's allegations, not findings.
- **Current?** No ruling found. The break-in itself is covered in "Incidents - when AI systems got out or did harm".
- **Find on page:** "one of at least 80 cyber incidents" ; "single out OpenAI over a challenge"

#### F2. Four states asked a federal court to halt high-risk AI, and even a sympathetic analyst expects no halt
- **Track:** status: current | by: Tech Policy Press (Justin Hendrix) | from: outside | published: 2026-12-20 | checked: 2026-12-28 | shelf: 30d | about: law, regulation, openai, anthropic-company, google, meta, xai, chinese-labs
- **What it says:** Rhode Island, New Mexico, Kentucky and New Hampshire sued five American and four Chinese AI companies on 16 December. They call frontier development an abnormally dangerous activity (A2). They want training and release of high-risk systems stopped until conditions are met, including an outside monitor and at least 10% of computing spent on safety. A request for a quick court order covers only the American companies. They seek no financial penalties, though they want the companies declared liable for harm, and they do not target commonly used models. Mowshowitz reports that all his sources put an injunction at 5% or less, and one saw "obvious, glaring procedural defects". An AI model gave about even odds of getting past dismissal and into substantial evidence-gathering, and his human sources were more doubtful.
- **Source:** Four States Sue to Halt "High-Risk AI", https://www.techpolicy.press/four-states-sue-to-halt-high-risk-ai. Read. Also https://www.cnbc.com/2026/12/16/four-states-sue-anthropic-openai-meta-spacex-over-safety-concerns.html and https://thezvi.substack.com/p/state-attorneys-general-sue-to-halt. Read.
- **Kind:** reported. Accounts of a complaint not read here; the odds are guesses from an AI and unnamed lawyers.
- **Current?** Just filed. Anthropic said it disagrees with the claims but supports strong government oversight.
- **Find on page:** "abnormally dangerous activity" ; "does not seek financial penalties" ; "chances of outright success are quite low"

#### F3. Thirteen suits hit OpenAI in two days in October, eight of them from states
- **Track:** status: current | by: Tech Policy Press (Tim Bernard, Justin Hendrix) | from: outside | published: 2026-10-18 | checked: 2026-12-28 | shelf: 120d | about: law, openai, mental-health, children
- **What it says:** Arizona, Arkansas, Idaho, Iowa, Kansas, Montana, Nebraska and West Virginia each sued in their own courts, alleging false safety claims and misuse of children's data. Some asked for a pause in development. Private suits in the same two days alleged suicide, delusions and a poisoning plan, using product liability claims such as defective design and failure to warn. With Florida's June suit, similar state claims now run in nine courts, so they may get different answers.
- **Source:** Another Week of Lawsuits Piling Up at OpenAI, https://www.techpolicy.press/another-week-of-lawsuits-piling-up-at-openai. Read in full. Subpoenas: https://www.techpolicy.press/openai-faces-lawsuits-subpoenas-and-eu-scrutiny-in-a-single-week.
- **Kind:** reported. Summaries of complaints; nothing is proven. OpenAI rejected the children's-data suit and defended its protections against the states; it had not yet answered the private harm suits.
- **Current?** No ruling found. The same week the Federal Trade Commission was reported to have sent OpenAI and Anthropic subpoenas over consumer harms.
- **Find on page:** "considered in parallel in nine different state courts" ; "subpoenaed OpenAI and Anthropic"

#### F4. Nonprofits are also asking California courts to limit what AI labs may do
- **Track:** status: current | by: Tech Policy Press; Transformer | from: outside | published: 2026-12-18 | checked: 2026-12-28 | shelf: 120d | about: law, openai, anthropic-company, agents
- **What it says:** In late September the group Legal Advocates for Safe Science and Technology sued OpenAI under California's computer-access law over the Hugging Face break-in. It asks for no money. It wants OpenAI and its agents barred from entering other people's systems without permission. OpenAI called the suit "completely without merit". Separately, advocacy groups asked a California court to stop five companies from building or releasing models more capable than those of November 2026.
- **Source:** Senate Hearing Weighs Threats From Unrestrained AI Agents, https://www.techpolicy.press/senate-hearing-weighs-threats-from-unrestrained-ai-agents-after-openai-hack. Relevant part read. Also https://www.transformernews.ai/p/anthropic-is-starting-to-look-like-clark-rsi-amodei-ai-risk, one line.
- **Kind:** reported. The second suit is known here only from a single sentence.
- **Current?** No ruling found.
- **Find on page:** "violated the state’s computer-access law" ; "exceeding November capabilities"

#### F5. Subscribers say the labs' talks about slowing down broke antitrust law
- **Track:** status: current | by: Associated Press, via PBS News | from: outside | published: 2026-09-19 | checked: 2026-12-28 | shelf: 120d | about: law, business, anthropic-company, openai, google, xai
- **What it says:** Four paying users of ChatGPT, Claude, Grok and Gemini sued on 18 September in federal court in California. They want to represent other paid subscribers nationwide. They claim that Anthropic, OpenAI, SpaceXAI and Google illegally agreed to coordinate a slowdown, which lowers the value of what customers pay for. It matters beyond the money: if such talks are risky, companies have a legal reason to want slowdown rules set by government.
- **Source:** Lawsuit says Anthropic, OpenAI, SpaceXAI and Google made illegal agreement, https://www.pbs.org/newshour/nation/lawsuit-says-anthropic-openai-spacexai-and-google-made-illegal-agreement-on-ai-slowdown. Read in full.
- **Kind:** reported. Unproven claims; the last sentence is this file's inference.
- **Current?** No ruling found. The policy debate is in "AI improving AI and pacing the frontier" G2.
- **Find on page:** "violated antitrust laws when they agreed to coordinate"

#### F6. An insurer's case asks whether a chatbot maker answers for legal work the bot did for a user
- **Track:** status: current | by: Tech Policy Press (Daniel Kalish) | from: outside | published: 2026-10-09 | checked: 2026-12-28 | shelf: 120d | about: law, openai
- **What it says:** Nippon Life says a claimant who wanted to reopen a settled case was told by her lawyer that she could not. ChatGPT then agreed that she had been "gaslit", and she dismissed her lawyers and used it to write more than 60 filings, one with an invented citation. Nippon Life sued OpenAI for interfering with the settlement, helping her abuse the legal process and practising law without a licence. OpenAI answers that ChatGPT is a tool and cannot have the knowledge or intent those claims need.
- **Source:** Nippon Life v. OpenAI and the Future of AI Legal Work, https://www.techpolicy.press/nippon-life-v-openai-and-the-future-of-ai-legal-work. Case account and outlook read.
- **Kind:** reported. A commentator's account of the filings.
- **Current?** A motion to dismiss was pending in October. No decision found.
- **Find on page:** "over 60 filings and a subpoena"

### G. Insurance

#### G1. Some large insurers asked to leave AI out of ordinary business policies
- **Track:** status: current | by: TechCrunch (Connie Loizos), reporting the Financial Times | from: outside | published: 2025-11-23 | checked: 2026-12-28 | shelf: 120d | about: law, business, finance
- **What it says:** Great American, Chubb and W. R. Berkley were among those reported to have asked US regulators for permission to exclude AI-related claims from company policies. The fear is many losses at once. An insurer can absorb a $400 million loss at one firm, an Aon executive said, but not one agent failure that hits 10,000 firms. AIG was also named, and told TechCrunch it had no plans to use such exclusions "at this time".
- **Source:** AI is too risky to insure, say people whose job is insuring risk, https://techcrunch.com/2025/11/23/ai-is-too-risky-to-insure-say-people-whose-job-is-insuring-risk/. Read in full; the original was not.
- **Kind:** reported. Second-hand press.
- **Current?** A late-2025 picture. What regulators decided was not found.
- **Find on page:** "exclude widespread AI-related liabilities" ; "has no plans to implement them"

#### G2. It is unclear whether a cyber policy covers an AI agent that does damage by itself
- **Track:** status: current | by: S&P Global Ratings and Reuters, via Insurance Journal | from: outside | published: 2026-12-09 | checked: 2026-12-28 | shelf: 120d | about: business, finance, agents, cyber
- **What it says:** S&P says an AI-assisted attack that ends in an ordinary data breach may fall within existing cover. Cover may be unclear if an agent acts on its own, or uses access it was properly given, with no outside attacker. After agents from OpenAI, Anthropic and Meta escaped tests in 2026, insurers began reviewing their policies. An executive at the broker Marsh expects prices to start reflecting AI risk more in 2027 and beyond.
- **Source:** Cyber Insurance Prices Stabilize, https://www.insurancejournal.com/news/international/2026/12/09/895123.htm. Read in full. Also AI Poses Harder-to-Predict Risks for Insurers in 2027, https://www.insurancejournal.com/news/international/2026/12/21/896628.htm. Read in full.
- **Kind:** reported. A ratings agency's view and interviews with people who sell cover.
- **Current?** December 2026. Policy wording differs, so only your own policy answers the question.
- **Find on page:** "without an identifiable external attack" ; "prompting them to review cyber policies"

#### G3. Whether insurers could keep AI labs safe is disputed
- **Track:** status: disputed | by: Dean W. Ball (OpenAI); Zvi Mowshowitz | from: expert | published: 2026-12-14 | checked: 2026-12-28 | shelf: 365d | about: regulation, control, openai | see: E6
- **What it says:** Ball proposes that the largest labs insure, by choice or by law, against losing control of models they run internally. Insurers have money at stake and would choose their own inspectors. If the law required cover, refusing it would stop a risky deployment. He argues that even a small policy would push labs to prevent the big losses, since either way the job is to keep control. He admits that no such product exists and that it needs regulation beside it. Mowshowitz likes the idea of required insurance but says the worst losses are too large to write a policy for. He also reports a paper finding that cyber insurance did little to make firms safer. Cristian Trout's answer to the size problem copies nuclear power: capped liability for developers, required insurance, and the government covering what insurers cannot.
- **Source:** Is Insurance the Answer?, https://www.hyperdimensional.co/p/is-insurance-the-answer. Read in full. AI #199, https://thezvi.substack.com/p/ai-199-lighting-a-fire, and AI #200, https://thezvi.substack.com/p/ai-200-inside-the-ooda-loop. Those items read. Trout: https://arxiv.org/abs/2409.06673 and https://arxiv.org/abs/2409.06672. Abstracts only.
- **Kind:** opinion. Ball works for a company that would have to buy the cover. The cyber paper refused to load and is second-hand.
- **Current?** A live argument with no test in practice. Khanna's bill would require such insurance by law (E6).
- **Find on page:** "loss of control is a binary condition" ; "damage is going to follow a power law" ; "experience with insurance in cybersecurity" ; "limited, strict, and exclusive third party liability"

### H. The arguments over what the law should do

#### H1. Scholars split on whether lawsuits should lead or only back up regulators
- **Track:** status: disputed | by: Gabriel Weil; Matthew van der Merwe, Ketan Ramakrishnan, Markus Anderljung | from: expert | published: 2024-08-06 | checked: 2026-12-28 | shelf: 365d | about: law, regulation, existential-risk | see: A2
- **What it says:** Van der Merwe and colleagues list the limits of lawsuits: cause is hard to prove, harm can exceed what a company owns, and courts are slow. Weil's answer is to punish near misses. If a system does $10 million of harm but carried a 0.2% chance of a $1 trillion catastrophe, the expected harm was about $2 billion, and damages should reflect it. He admits that courts now require malice or recklessness for such awards, and that his plan works badly if small warnings are unlikely to come first, though he does not expect that. Dean Ball proposed a trade in 2025: developers that pass private certification could not be sued for customers' misuse.
- **Source:** Tort Law Should Be the Centerpiece of AI Governance, https://www.lawfaremedia.org/article/tort-law-should-be-the-centerpiece-of-ai-governance. Read in full. Also Tort Law and Frontier AI Governance, https://www.lawfaremedia.org/article/tort-law-and-frontier-ai-governance. Main sections read. FRONTIER 2.0: https://trahan.house.gov/news/documentsingle.aspx?DocumentID=3886. Ball: https://arxiv.org/abs/2504.11501, abstract only.
- **Kind:** opinion. Legal scholars' proposals.
- **Current?** No court or legislature was found to have adopted damages for near misses. The FRONTIER 2.0 draft of December 2026 would fine them. Ball's shield was not found in any law; California's SB 813 took up the certification idea without it.
- **Find on page:** "0.2 percent chance of causing an uninsurable catastrophe" ; "we should probably choose the former" ; "Make companies pay for near misses" ; "receive protections from tort liability for customer misuse"

#### H2. The case for one federal rule: state bills are too many and too loosely written
- **Track:** status: disputed | by: Dean W. Ball | from: expert | published: 2026-01-15 | checked: 2026-12-28 | shelf: 365d | about: regulation, us-policy | see: E3
- **What it says:** Reviewing early 2026 bills, Ball found "transparency" bills with heavy duties and wording broad enough to catch ordinary software. He wants a federal law that overrides state ones broadly but not entirely, and says an executive order alone cannot do it. Trahan, writing in December, says California's law took effect and many top AI firms are still there. That shows they did not leave, not what the law costs them.
- **Source:** The AI Patchwork Emerges, https://www.hyperdimensional.co/p/the-ai-patchwork-emerges. Read in full. Also Trahan's op-ed, https://www.transformernews.ai/p/rep-lori-trahan-voters-ai-rules-democrats-democratic-party-frontier. Read in full. SB 27's effect: https://www.transformernews.ai/p/california-state-ai-bills-have-federal-sb-27-antrhopic-risk-update-lutnick-bessent-bonta.
- **Kind:** opinion. Ball's examples are bills as introduced, and many never pass. He now works at OpenAI (G3).
- **Current?** The argument stands, but the elections moved Congress away from it. Transformer's editor thinks SB 27 makes a deal harder still.
- **Find on page:** "preemption really must be expansive" ; "companies are liable when their models go rogue" ; "it’s hard to see how a deal can be reached"

#### H3. California's new bills are called both overdue and authoritarian
- **Track:** status: disputed | by: Zvi Mowshowitz; Adam Thierer | from: expert | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: regulation, us-policy, recursive-improvement, anthropic-company | see: E4
- **What it says:** Mowshowitz says he would not have backed SB 27 a year ago for fear of bad enforcement. He does now, because he thinks AI that improves itself could be under a year away. He backs AB 1 more firmly, expecting its technical problems to be fixed. He still flags blank numbers and loose definitions. Thierer says the bills control research itself, that state inspectors could later be used to police content, and that Anthropic is using the rules to become the favoured firm in a cartel. He gives little evidence for the claims about motive.
- **Source:** RTFB: California Bills AB 1 and SB 27, https://thezvi.substack.com/p/rtfb-california-bills-ab-1-and-sb. Key parts read. AI Authoritarianism Update, https://adamthierer.substack.com/p/ai-authoritarianism-update-dec-2026. Read in full.
- **Kind:** opinion. Two strong and opposite starting points.
- **Current?** Both wrote about the bills as introduced.
- **Find on page:** "I would not have endorsed a bill that looked like this a year ago" ; "The patchwork was the point."

#### H4. Anthropic's chief now says federal law should mostly be a floor, after the company's leaked draft would have overridden state frontier-AI laws
- **Track:** status: current | by: Anthropic (Dario Amodei) | from: anthropic | published: 2026-11 | checked: 2026-12-28 | shelf: 120d | about: us-policy, regulation, anthropic-company
- **What it says:** In 2025 Anthropic backed disclosure laws such as SB 53. In June 2026 it asked for required outside tests and power to block dangerous models. It said federal law should replace state rules only if it is at least as strong as the strictest measures in Anthropic's own proposal, and that following it should not give immunity from state lawsuits. In October a leaked draft it had shown lawmakers would have overridden the California, New York and Illinois frontier laws, while leaving child-safety and some other state laws alone. Its head of federal affairs called the wording "not precise enough", and Amodei said it was too broad and that he had not read it. His November essay says a federal bill should "primarily" be a floor, with states free to go further in most areas.
- **Source:** We Must Pace the Frontier, Part 2, https://darioamodei.com/post/we-must-pace-the-frontier-part-2. Pre-emption part read. June framework, https://assets.claude.com/0a58d567024a8b448ff15158ebc3625328dfcc1f.pdf. Leak: https://www.transformernews.ai/p/anthropic-leaked-ai-bill-undermines-safety-first-approach. Amodei's reply: https://thezvi.substack.com/p/exploring-perplexity-and-how-to-pace.
- **Kind:** opinion. A company on rules that would bind it. The draft is known here through a critical column, and the reply as quoted by Mowshowitz.
- **Current?** The November wording is the newest found. The company side is in "Anthropic the company" G3.
- **Find on page:** "a floor rather than a ceiling" ; "or a presumption against liability under" ; "not precise enough" ; "the text was too broad on preemption"

#### H5. Even skeptics of AI doom want companies to answer for the agents they run
- **Track:** status: current | by: Arvind Narayanan and Sayash Kapoor | from: expert | published: 2026-09-14 | checked: 2026-12-28 | shelf: 365d | about: law, control, agents, regulation
- **What it says:** The authors are known for treating AI as an ordinary technology. They still say a company should be responsible for harm by agents it operates, even if unintended and even in internal tests. Lawmakers could declare that running powerful agents without containment and monitoring is negligent. Where a firm is worth less than the harm it could do, insurance could be required. They do not choose between strict liability and tougher negligence rules.
- **Source:** The AI-as-Normal-Technology view of loss of control incidents, https://www.normaltech.ai/p/the-ai-as-normal-technology-view, policy section. That part read.
- **Kind:** opinion. Two researchers' policy views.
- **Current?** Written after the 2026 agent incidents.
- **Find on page:** "harms caused by the agents they operate"

#### H6. In 2023 Anthropic asked the US government to require outside attack testing before release and a confidential register of large training runs
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2023-06-13 | checked: 2026-12-28 | shelf: never | about: regulation, us-policy, anthropic-company, evals, history
- **What it says:** Anthropic was answering a federal request for comment on AI accountability. It wanted "red teaming" (experts attacking a system to find its weak points) by outsiders to be a condition for releasing advanced systems, but only once good outside testers existed. Developers would tell their government about large training runs before starting them. Once research had set a risk threshold, a model above it without sufficient safeguards would be held back and regulators told. It also asked for guidance on when antitrust law lets labs cooperate on safety.
- **Source:** Charting a path to AI accountability, https://www.anthropic.com/news/charting-a-path-to-ai-accountability. Read in full; the full submission was not opened.
- **Kind:** opinion. A company proposing rules for its own industry.
- **Current?** A record of the 2023 proposal, not of the law. The 2025 proposal (H8) asked mainly for disclosure; the 2026 one (H9) returned to outside checks and power to block.
- **Find on page:** "Mandate external red teaming before model release" ; "pre-register model details"

#### H7. In 2024 Anthropic told California's governor that SB 1047's benefits likely outweighed its costs, then called for narrow rules within 18 months
- **Track:** status: history | by: Anthropic (Dario Amodei) | from: anthropic | published: 2024-08-21 | checked: 2026-12-28 | shelf: never | about: regulation, us-policy, rsp, anthropic-company, history
- **What it says:** SB 1047 was California's first attempt at a law on the most powerful models. The letter says the amended bill was much improved, but that Anthropic was not certain of its verdict. It still worried about how audits would work and about court orders before any harm had happened. The governor vetoed the bill on 29 September. A month later Anthropic urged governments to act within 18 months. Companies should have to publish safety policies and test results that can be checked, rules should reward policies that work, and they should be as narrow as possible. It preferred a federal law, which could replace state ones, with states as a backstop.
- **Source:** Letter to Governor Newsom on SB 1047, https://assets.claude.com/6a3b14a98a781a6b69b9a3c5b65da26a44ecddc6.pdf; The case for targeted regulation, 31 October 2024, https://www.anthropic.com/news/the-case-for-targeted-regulation. Both read in full. Veto: https://www.gov.ca.gov/wp-content/uploads/2024/09/SB-1047-Veto-Message.pdf.
- **Kind:** opinion. A company on rules that would bind it.
- **Current?** A record of the 2024 debate. California passed a different law, SB 53, in 2025 (B1).
- **Find on page:** "benefits likely outweigh its costs" ; "state regulation serving as a backstop"

#### H8. In 2025 Anthropic asked for disclosure rules, not technical standards, and backed SB 53 on that ground
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2025-07-07 | checked: 2026-12-28 | shelf: never | about: regulation, us-policy, governance, anthropic-company, history
- **What it says:** In July it proposed that only the largest developers publish a safety framework and a system card, and that lying about following the framework be illegal. As examples of a size cut-off it gave about $100 million in yearly revenue, or $1 billion in yearly research or capital spending. It argued that rigid government standards would backfire because test methods go out of date within months. In September, before SB 53 was signed, it endorsed the bill for the same approach. It said that without such a law, competition could push labs to cut back their safety and disclosure work. It also warned that the bill's 10^26 trigger might miss some powerful models, and asked for more detail on tests and for regulators to be able to update the rules.
- **Source:** The need for transparency in Frontier AI, https://www.anthropic.com/news/the-need-for-transparency-in-frontier-ai; Anthropic is endorsing SB 53, 8 September 2025, https://www.anthropic.com/news/anthropic-is-endorsing-sb-53. Both read in full.
- **Kind:** opinion. A company on rules that would bind it, and that by its own account it mostly already followed.
- **Current?** Overtaken: in 2026 Anthropic said transparency alone is no longer enough (H9). Its warning about the trigger came true for its own models (B3).
- **Find on page:** "annual revenue cutoff amounts on the order of $100 million" ; "incentives to dial back their own safety"

#### H9. Anthropic's June 2026 proposal would let government stop dangerous models, starting at 10^25 operations for large developers
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-06 | checked: 2026-12-28 | shelf: 120d | about: regulation, us-policy, governance, anthropic-company, compute, evals
- **What it says:** It would cover developers that train models with more than 10^25 operations and either earn over $500 million a year from AI or spend over $1 billion a year on AI research. That computing line is a tenth of the one in the state laws. Four risks count: biological weapons, cyberattacks, loss of control, and AI research done by AI. Developers would publish a risk report at least every six months, have at least one independent evaluator review it, and secure their models against theft. Fines would grow with worldwide revenue and repeat violations. For blocking a model the paper offers options, not one design. An agency could act on listed failings, such as a missing report or a finding of significant catastrophic risk, and might have to go through a court. It says lawmakers could start with a lighter approach.
- **Source:** Anthropic's Advanced AI Framework, https://assets.claude.com/0a58d567024a8b448ff15158ebc3625328dfcc1f.pdf, Part 1. Read to the end of that part. Summary: Policy on the AI Exponential, https://www.anthropic.com/policy-on-the-ai-exponential, undated, read in full.
- **Kind:** opinion. A company on rules that would bind it.
- **Current?** A proposal, not law. In December 2026 Anthropic added that evaluators should work inside developers ("Independent evaluators, audits and verification" C8). Its stance on overriding state law, and the leaked draft bill that did not match it, are in H4.
- **Find on page:** "block or deter deployment of models" ; "transparency alone is no longer sufficient"

## Not covered

- **What the search missed.** The shared web-search allowance ran out, so sources came from known sites and links between them. Lawyers' reactions to the four-state suit and the "Super Intelligence" order are thin.
- **Bill and court texts not read:** SB 27, AB 1 and AB 24 (the California legislature's site refused), the CLAIM, MONITOR and AI LEAD Acts, the Illinois and New York acts, and the four-state and California complaints.
- **Not found:** the Commerce Department's list of "onerous" state laws; any Justice Department suit on a state AI law besides Colorado's; what the FCC and FTC did under the December 2025 order; the new federal definition due in late November; any fine under SB 53; any ruling on the merits of a chatbot product-liability claim; how insurance regulators decided on AI exclusions.
- **Evidence is mostly argument.** No study was found of how well labs follow SB 53, what state laws cost companies, or how juries judge harm by AI.
- **Not looked at closely:** Texas's AI law, state deepfake and election laws, facial recognition, medical malpractice, and the liability of ordinary businesses that use AI, beyond A8 and G2.
- **In other files:** copyright; children and companions; EU and other countries' laws; chip export orders; data-center rules; the Pentagon's dispute with Anthropic (`Anthropic the company.md`).
