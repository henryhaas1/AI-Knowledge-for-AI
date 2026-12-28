# AI business, funding and the bubble question

What AI earns, what it costs, who is paying for the build-out, and whether it is a bubble, including the autumn 2026 sell-off. Anthropic's own finances are in `Anthropic the company.md` and OpenAI's in `OpenAI.md` (group G). Chip rents, chip lifetimes and Nvidia's deals are in `AI chips and the supply chain.md` (group F). Whether AI pays off for the firms that buy it is in `Business, law and finance.md`.

Words used here: *capital spending* (capex) is money spent on long-lived things such as buildings and chips. *Hyperscalers* are the giant cloud companies, usually Amazon, Alphabet (Google), Microsoft, Meta and Oracle. *Neoclouds* are newer firms, such as CoreWeave, that mostly rent out AI chips. *Annualized revenue* is a recent month multiplied by twelve, not a year of sales. A *token* is a piece of a word, the unit AI use is billed in. This file records events and arguments. It is not investment advice.

## In short
As of 2026-12-28.

- **The revenue is real and grew very fast.** OpenAI's and Anthropic's combined annualized revenue rose from about $30 billion to $105 billion in the first eight months of 2026. Growth then slowed, but how much is disputed: one estimate for the autumn is about 11% a month, another is 12% over three months (A1).
- **The two leading labs now look very different.** In the third quarter Anthropic reported $17.0 billion of revenue and a small operating loss. OpenAI told investors it had about $10 billion and an adjusted operating loss larger than that; on a similar adjusted basis Anthropic made about $2.5 billion. The two count sales and costs differently, so compare the direction, not the decimals (A2).
- **AI is getting cheaper to buy, and that cuts both ways.** Reaching a fixed test score costs roughly 5 to 13 times less each year, depending on the study, while the newest top models can cost more to run. On OpenRouter and among Ramp's customers, use kept rising in autumn 2026 while spending barely did (B1, B4, B5).
- **The build-out has outgrown the cash behind it.** Five hyperscalers spent about $230 billion on capex in the third quarter against $199 billion of cash from operations. That covers all their equipment, not only AI. The gap is filled from savings, borrowing and new shares (C1, C2, C5).
- **Much of the promise to pay is outside reported debt.** Researchers at the Bank for International Settlements (BIS) count about $1.2 trillion of signed leases that have not started, more than twice the big cloud firms' reported debt. They cannot trace who holds over a sixth of AI borrowing. Their loss test covered only US insurers: first losses looked bearable, but knock-on effects could make them much larger (C3, C4).
- **AI shares fell hard in autumn 2026; the wider market has mostly recovered.** By mid-December AI stocks had lost about a quarter in two months, and the S&P 500 had been nearly 12% below its peak. By 24 December the S&P 500 was within 5% of its record and up on the year, but Nvidia was still about 40% below its high. Most reports written on 15 or 16 December miss the rebound (F1).
- **Whether it is a bubble is unsettled.** Bulls point to agents, sold-out computing and profitable giants. Bears point to two customers behind most demand, falling prices and trillions in commitments. When an industry's shares have doubled in two years, about half the time a crash followed (E1, G1, G2, G3).
- **A bust would probably hurt investors more than the economy.** Jason Furman estimates about one point off US growth and probably no recession if shares fall 25%, and a bust is not his main forecast. Others see AI holding up more of the economy than he does (G4, G5).
- **What to do with this.** Before using a "revenue needed" figure, check whether it is per year, cumulative or lifetime (D1, D2, D3). Before using a sell-off figure, check which stocks and which dates. If you build on AI, expect prices for today's ability to keep falling, and watch your cost per finished task, since agents can use far more tokens (A7, B1).

## Where sources disagree

- **Is it a bubble?** No: Ben Thompson (G1), and Azeem Azhar's Exponential View as of June (E6). Yes: Ed Zitron (G2) and Gary Marcus (G3). In between: Goldman Sachs, which says the spending holds up only if token use grows faster than prices fall (D1), and Jason Furman, who treats a bust as possible but not his main case (G4). Revenue spread across many paying customers, not two labs, would settle most of it, and so would two years of cloud profits after the new chips' wear is charged.
- **How fast is growth slowing?** Joan Cabezas, writing for Epoch, puts the two labs at about 10.8% a month from June to October. The Economist, as quoted by Furman, finds 12% over three months to October (A1). OpenAI's rate was reported at about $50 billion in both September and November, so the choice of data and months matters. OpenAI's public filing would help.
- **How much revenue is needed?** Goldman says about $300 billion a year for the big clouds to break even. Capital Economics says $1.7 to $1.9 trillion a year. Gartner says $8.5 trillion in total by 2030, and David Cahn says $1.5 trillion over the life of one year's equipment (D1, D2, D3). These are answers to different questions, with different profit targets and time spans, so they should not be ranked.
- **Do the labs make money underneath?** Dario Amodei, using made-up round numbers, says each model can earn its cost back while the company loses money building the next, larger one (A5). Epoch's estimate for GPT-5 found that it did not repay its research before being replaced (A4). Audited accounts that split serving from training would settle it.
- **Do price cuts raise total spending?** A study of early API buyers found demand rises slightly more than prices fall. Anthropic's own data, comparing tasks, found use rises much less than cost falls (B2, B3). Neither is a controlled price test on 2026's agents.
- **How much does AI hold up the US economy?** Capital Economics says a quarter to a third of the past year's growth, and Mark Zandi of Moody's 0.9 points of an estimated 2.6% in 2026; both count stock-market gains. Furman's model says the build-out alone has raised the level of GDP by only about 0.3%, or 0.6% with stock gains, because most of the equipment is imported (G5). The first two measure a share of one year's growth and Furman a total effect on the size of the economy, so the figures are not directly comparable.
- **Do chips last long enough to pay back?** See `AI chips and the supply chain.md` F5 and F6. Rents rose through much of 2026, against the forecast of a fast collapse, but have wavered since.

## Findings

### A. What AI earns and what it costs

#### A1. OpenAI's and Anthropic's combined revenue rate more than tripled in eight months, then slowed
- **Track:** status: partly | by: Epoch AI (Josh You, Lynette Bye); Joan Cabezas | from: expert | published: 2026-08-27 | checked: 2026-12-28 | shelf: 120d | about: openai, anthropic-company, business | see: A2
- **What it says:** The two labs' annualized revenue together tripled in 2024, grew more than fourfold in 2025, and went from $30 billion to $105 billion by August 2026. Every other company devoted to building models was under $1 billion when last reported, in late 2025 or 2026. That leaves out Google and Meta, whose AI sales cannot be separated. A later guest post for Epoch puts the pair near $120 billion in September and growing about 10.8% a month from June to October, close to its long-run pace outside two surges. The Economist, quoted by Furman (G4), found much slower growth for AI developers: 12% over the three months to October, down from 80 to 90% in spring. Furman adds that not every indicator agrees.
- **Source:** An update on AI's most important number, https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number; What happens if AI revenue growth doesn't slow?, https://epochai.substack.com/p/what-happens-if-ai-revenue-growth. First read in full, second in part. The Economist was not opened.
- **Kind:** measured. Built from company statements and press reports, not audited accounts. Anthropic counts the full price of sales made through cloud partners and OpenAI only its share, which flatters Anthropic. The guest author, an independent researcher, also invests in data and computing.
- **Current?** The totals hold for their dates; the growth since then is contested.
- **Find on page:** "from $30B to $105B combined" ; "10.8% from June to October 2026"

#### A2. In the third quarter Anthropic outsold OpenAI and lost far less on operations
- **Track:** status: current | by: CTOL Digital; CNBC | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: openai, anthropic-company, business, finance
- **What it says:** OpenAI told investors it made about $10.0 billion of revenue and an adjusted operating loss of about $10.9 billion. Anthropic's filing shows $17.0 billion of revenue, an adjusted operating profit of about $2.5 billion, and a $567 million operating loss under standard accounting. OpenAI's loss under standard accounting is not public. Anthropic's net loss was $23.3 billion; over the first nine months most of its net loss was a change in the paper value of convertible notes and similar items. Neither trend is simply good. OpenAI's loss grew from $10.1 billion the quarter before, though it shrank as a share of sales. Anthropic's quarterly growth slowed from 144% to 47%, while its computing costs rose 77%.
- **Source:** OpenAI weighs a spring IPO, https://www.ctol.digital/news/openai-spring-2027-ipo-february-filing-valuation-microsoft-softbank; Anthropic reports $17 billion in Q3 revenue, https://www.cnbc.com/2026/11/02/anthropic-ant-s-1-quarter-financials.html. Both read in large part.
- **Kind:** reported. Anthropic's numbers come from its share-sale filing. OpenAI's are private disclosures relayed by the press. The two firms' adjustments have not been reconciled.
- **Current?** The latest quarter available. More in `OpenAI.md` G1 and `Anthropic the company.md` C1 and C2.
- **Find on page:** "ran a $10.9 billion adjusted operating loss" ; "a steep drop from 144% growth"

#### A3. Computing was most of the cost at three AI labs, and at OpenAI most research computing went on experiments
- **Track:** status: current | by: Epoch AI (Luke Emberson, Yafah Edelman, Josh You) | from: expert | published: 2026-02-04 | checked: 2026-12-28 | shelf: 365d | about: compute, business, chinese-labs, openai
- **What it says:** At Anthropic, MiniMax and Z.ai, computing was 54% to 62% of spending in 2025. Staff were under a quarter at the two Chinese labs; Anthropic's could not be separated out. Anthropic spent about twice what it earned. Epoch's text says two to three times for all three, but its own table shows about six times at MiniMax and twelve at Z.ai. A separate estimate for OpenAI in 2024, based on press reports, gives about $5 billion for research computing and $2 billion for serving users. Only a small part of the $5 billion went on the final training runs of released models. So the price of a famous training run says little about what a model really cost.
- **Source:** Compute accounts for the majority of expenses of AI companies, https://epoch.ai/data-insights/company-spending-breakdown; Most of OpenAI's 2024 compute went to experiments, https://epoch.ai/data-insights/openai-compute-spend. First read in full, second's findings and method.
- **Kind:** measured. From filings and press reports, over different periods of 2025. The first page's chart table labels $9.7 billion as Anthropic's 2025 revenue; its data notes show that this is spending, with revenue near $4.5 billion. Epoch calls its Anthropic estimates somewhat speculative.
- **Current?** Yes for the pattern. The dollar figures are old: Anthropic's sales have since passed its adjusted costs (A2).
- **Find on page:** "compute is the dominant expense" ; "OpenAI spent billions of dollars on compute in 2024"

#### A4. Serving GPT-5 made a gross profit, but too little to repay its research before it was replaced
- **Track:** status: current | by: Epoch AI (Jaime Sevilla, Hannah Petrovic, Anson Ho) with Exponential View | from: expert | published: 2026-01-28 | checked: 2026-12-28 | shelf: 365d | about: openai, business, gpt-5, inference | see: A5
- **What it says:** Over GPT-5's roughly four months as the leading model, the authors estimate $6 billion of revenue and about $4 billion spent running it. That is a gross margin near 30%, against 60% to 80% for ordinary software. After staff, marketing and office costs, but before research, it roughly broke even. The gross profit of about $2 billion compares with about $5 billion of research in the four months before launch. The authors still think labs could well become profitable, for example through business customers, advertising and cheaper running costs.
- **Source:** Can AI companies become profitable?, https://epoch.ai/gradient-updates/can-ai-companies-become-profitable. Read through the conclusion; figures revised 6 March 2026.
- **Kind:** measured. An outside estimate from press reports. The margin could be anywhere from 25% to 45%. Epoch discloses commercial ties to OpenAI and Anthropic.
- **Current?** Yes as the most careful public estimate for one model. It covers late 2025 and one company.
- **Find on page:** "it seems to be about 30%" ; "decidedly unprofitable over its full lifecycle"

#### A5. Anthropic's chief says the real danger is misjudging demand when buying computers early
- **Track:** status: current | by: Anthropic (Dario Amodei) | from: anthropic-person | published: 2026-02-13 | checked: 2026-12-28 | shelf: 365d | about: anthropic-company, compute, business, inference | see: A4
- **What it says:** Amodei offers a simple model. Half of a lab's computing serves customers at a gross margin above 50%, and half trains the next model. Profit then appears when a lab guessed demand too low, and losses when it guessed too high. Computers must be ordered a year or more ahead, so being wrong about growth by even one year could bankrupt a firm that bought as if it were certain. That is his main stated reason for not buying even more. He also gives an example in which a model repays its own training cost while the company loses money because the next model costs far more.
- **Source:** Dario Amodei on the Dwarkesh Podcast, https://www.dwarkesh.com/p/dario-amodei-2, the sections on computing and profitability. Those sections read.
- **Kind:** opinion. By a chief executive with a stake in being believed. He called the numbers illustrative, not Anthropic's accounts.
- **Current?** The argument stands, and matters more since Anthropic has committed about $895 billion (`Anthropic the company.md` D1).
- **Find on page:** "profitability happens when you underestimated" ; "there's no hedge on earth"

#### A6. Users get far more value from AI than its makers collect, which is the historical pattern
- **Track:** status: current | by: Stanford Digital Economy Lab (Erik Brynjolfsson, Avinash Collis and others); William Nordhaus | from: expert | published: 2026-04-13 | checked: 2026-12-28 | shelf: 365d | about: economy, adoption, history
- **What it says:** Researchers asked US adults who use chatbots how much money they would need to give them up for a month. Scaled up, the answers from March 2026 imply a benefit of $172 billion a year, up from $116 billion in July 2025. The benefit is very uneven: the average was $124.50 a month and the middle person's $11.40. Nordhaus found that from 1948 to 2001 US innovators kept only a tiny share of what their inventions were worth, a share the Stanford team puts at about 3%. So AI can be very useful and still disappoint its investors.
- **Source:** What is Generative AI Worth?, https://digitaleconomy.stanford.edu/app/uploads/2026/04/WhatsGenAIWorth.pdf; Schumpeterian Profits in the American Economy, https://www.nber.org/papers/w10433. First: abstract, introduction and discussion. Second: abstract only.
- **Kind:** measured. Online surveys of about 1,500 and 1,900 people making choices that were mostly hypothetical. Such answers can overstate what people would really accept.
- **Current?** Yes. The survey predates most consumer use of agents.
- **Find on page:** "increased from $116 billion to $172 billion" ; "only a minuscule fraction of the social returns"

#### A7. Several well-known AI apps spent more on delivering their product than they earned for part of 2026
- **Track:** status: current | by: The Next Web, relaying Bloomberg | from: outside | published: 2026-12-22 | checked: 2026-12-28 | shelf: 120d | about: startups, business, pricing, agents
- **What it says:** Gross margin is what is left of a sale after the cost of delivering it. Rogo, an AI tool for bankers, was at minus 167% at the end of the third quarter after its agent took on more complex tasks, and minus 47% in October. The main cost was the bill for AI models. The legal tool Harvey was at minus 50% in June, and Sierra at minus 19% in the second quarter. Perplexity went from minus 219% in late 2025 to plus 17% by the third quarter. Harvey and Perplexity recovered partly by moving work to open models or their own.
- **Source:** AI startups' gross margins went negative on model bills, https://thenextweb.com/news/ai-costs-negative-gross-margins-rogo-sierra-harvey-perplexity-bloomberg. Read in full; Bloomberg's original was not opened.
- **Kind:** reported. From one document and unnamed sources, plus Perplexity's finance chief and a Sierra spokesperson on the record. The Next Web did not verify the figures.
- **Current?** Yes. Three of the four were back above zero by December; Rogo expects to be in early 2027.
- **Find on page:** "Its gross margin was negative 167%"

### B. Falling prices and demand

#### B1. The cost of a fixed level of ability falls 5 to 13 times a year, while the best models get dearer to run
- **Track:** status: current | by: Epoch AI (Luke Emberson, David Roodman); MIT FutureTech (Hans Gundlach and others) | from: expert | published: 2026-09-22 | checked: 2026-12-28 | shelf: 365d | about: pricing, inference, benchmarks, reasoning
- **What it says:** Epoch finds that the cost of reaching a given test score has fallen about 47% a quarter since 2023, or 13 times a year. It counts the whole cost of answering, not the price per token. On three of its five main tests the fall was fastest just after a score was first reached. An earlier MIT study found 5 to 10 times a year, with the bill for running the newest frontier model rising 3 to 18 times a year. Together they explain how unit prices can collapse while total bills grow.
- **Source:** The plunging price of thought, https://epoch.ai/publications/the-plunging-price-of-thought; The Price of Progress, https://arxiv.org/abs/2511.23455. First: opening, data and method. Second: abstract and parts.
- **Kind:** measured. Epoch gives no margin of error and says not to read the figure as exact. Test scores are not the same as useful work, and models may be tuned to known tests.
- **Current?** Yes. More on the methods in `Making models cheaper, smaller and faster.md` A1 and `Reasoning models and thinking time.md` G2.
- **Find on page:** "has fallen about 47% per quarter" ; "the price of running frontier models is rising"

#### B2. Among early API buyers, price cuts raised use only a little more than in proportion
- **Track:** status: partly | by: Mert Demirer, Andrey Fradkin, Nadav Tadelis, Sida Peng | from: expert | published: 2025-12 | checked: 2026-12-28 | shelf: 365d | about: pricing, economy, adoption | see: B3
- **What it says:** Some argue that cheaper AI will always mean higher total spending, an idea called the Jevons paradox. This study of model use on OpenRouter and Microsoft Azure found short-run demand just over the break-even point. A 10% price cut raised use by a little over 10%, so total spending hardly changed. Open models were about 90% cheaper than closed ones of similar ability.
- **Source:** The Emerging Market for Intelligence, https://www.nber.org/papers/w34608, abstract. Abstract only.
- **Kind:** measured. The authors call the estimate preliminary and short-run. One works for Microsoft, one has been its paid consultant and one works for Amazon.
- **Current?** The method stands, but the data predates 2026's agents and the surge in open models (B4).
- **Find on page:** "limited scope for Jevons-Paradox effects"

#### B3. Anthropic found that businesses cared more about what a model could do than what it cost
- **Track:** status: partly | by: Anthropic (Economic Index team) | from: anthropic | published: 2025-09-15 | checked: 2026-12-28 | shelf: 365d | about: pricing, adoption, api | see: B2
- **What it says:** Comparing kinds of tasks sent to its API, Anthropic found that a task costing 10% less had only about 3% more use, after allowing for other differences. It reads this as a sign that ability and ease of setting up matter more than price.
- **Source:** Anthropic Economic Index, September 2025, https://www.anthropic.com/research/anthropic-economic-index-september-2025-report, chapter on API use. Pricing passages read.
- **Kind:** measured. By a seller with an interest in the answer. It compares different tasks at one time and is not an experiment in changing prices.
- **Current?** Partly. In 2026 buyers did move work to cheaper models (A7, B4), which suggests they became more careful about price.
- **Find on page:** "we find evidence of weak price sensitivity"

#### B4. On OpenRouter, tokens rose 52 times in 2026 but money only about 8 times
- **Track:** status: current | by: OpenRouter | from: outside | published: 2026-12 | checked: 2026-12-28 | shelf: 120d | about: pricing, open-weights, chinese-labs, agents
- **What it says:** OpenRouter is a service that passes requests to many models. From January to late November its average price per token fell 84%. List-price cuts explain little of that. The main causes were reusing stored input (caching), a move to open models, and agents that read much more than they write. Open models went from 31% of tokens in early December 2025 to 78% in late November 2026, but closed models still took nearly three-quarters of the money, and spending on them grew about sixfold. From early October weekly spending was flat for about six weeks while use kept climbing; it passed its October level only in the last week of November.
- **Source:** State of AI 2026, https://openrouter.ai/state-of-ai/2026. Sections on prices, agents and open models read.
- **Kind:** measured. One marketplace that attracts developers who shop on price. Large firms that buy directly from a lab are not in it.
- **Current?** Yes, as OpenRouter's picture only. See `Choosing a model across companies.md` A7 for what it means for choosing.
- **Find on page:** "the average price per token fell 84%" ; "nearly three-quarters of every dollar" ; "weekly spend has not kept pace"

#### B5. Among Ramp's US customers, AI spending almost stopped growing in autumn 2026, and 1% of firms do most of it
- **Track:** status: current | by: Ramp Economics Lab (Ara Kharazian) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: business, adoption, pricing, openai, anthropic-company
- **What it says:** Ramp sees the card and bill payments of over 100,000 US firms. Among those using its token-tracking product, spending on tokens in the week to 18 December was 0.6% higher than four weeks before, while tokens used rose 10.4%. In November the top 1% of firms paying for AI spent a median of about $9,656 per employee a month, and the median firm $16. In November Ramp said 1% of businesses supply 80% of its customers' payments to OpenAI and Anthropic. Other signs still rose: 57.8% of firms paid for AI in November, and AI's share of spending outside payroll went from 5.36% in October to 5.68%.
- **Source:** Ramp AI Index, https://ramp.com/data/ai-index; November 2026 letter, https://ramp.com/data/ai-index-nov-2026. Both read.
- **Kind:** measured. It covers only Ramp's customers. Ramp says the token figures do not represent all AI spending it sees, though they point the same way, and that past figures get revised.
- **Current?** Updated weekly, so look again.
- **Find on page:** "Total token spending rose 0.6%" ; "1% of businesses drive 80%"

### C. The build-out and who pays for it

#### C1. Five companies were set to spend over $800 billion on capital in 2026, with more to come in 2027
- **Track:** status: current | by: Business Insider (Lloyd Lee); Goldman Sachs (Ryan Hammond and others) | from: outside | published: 2026-10-30 | checked: 2026-12-28 | shelf: 120d | about: investment, data-centers, google, amazon, meta, microsoft
- **What it says:** Amazon, Alphabet, Meta, Microsoft and SpaceX spent $227 billion in the third quarter, up 20% on the second. They expected $803 to $828 billion for the year and signalled more for 2027. Microsoft trimmed its figure, citing delays at outside data-center builders. In September Goldman reported an average analyst forecast of $1.1 trillion for the largest cloud companies in 2027. Its own analysts expected $1.2 trillion, with growth slowing from nearly 100% in 2026 to 54% in 2027 and 12% in 2028.
- **Source:** AI hyperscalers' expected spending, https://finance.yahoo.com/technology/ai/articles/ai-hyperscalers-expected-finish-spending-081101595.html; AI capex, required revenues, and what's priced in the AI trade, https://www.gspublishing.com/content/research/en/reports/2026/09/24/17991761-4354-496a-bf3a-26b281c829fc.html. Both read in full.
- **Kind:** reported. Company guidance covers all capital spending, not only AI. The two sources count slightly different groups.
- **Current?** Yes until fourth-quarter results, due around the end of January 2027.
- **Find on page:** "between $803 billion and $828 billion" ; "exceeds cash flow from operations"

#### C2. In the third quarter five hyperscalers together spent more on equipment than the cash their businesses brought in
- **Track:** status: current | by: FourWeekMBA (Gennaro Cuofano); Epoch AI (Isabel Juniewicz) | from: outside | published: 2026-12-19 | checked: 2026-12-28 | shelf: 120d | about: investment, finance, data-centers, amazon, google, meta, microsoft
- **What it says:** Microsoft, Alphabet, Amazon, Meta and Oracle together spent about $230 billion against $199 billion of cash from operations. That is 116%, up from 63% a year earlier, and the first such quarter since at least early 2023. Microsoft alone still covered its spending. Epoch had predicted the crossing for about this quarter. It does not mean the firms lose money: they remain profitable, because equipment is charged against profit over years.
- **Source:** Capex topped operating cash at 5 of 6 AI spenders, https://fourweekmba.com/ai-capex-topped-operating-cash-at-5-of-6-ai-spenders-up-from-2; Hyperscaler capex is on trend to outpace their cash inflows, https://epoch.ai/data-insights/hyperscaler-capex-vs-cash-flow. Both read in full.
- **Kind:** measured. The first is a business blog's own arithmetic from company filings. It counts all equipment, leaves out finance leases, and uses Oracle's June to August quarter. IBTimes, counting four firms without Oracle over nine months, finds cash left over fell 99% (seen in a search result, not opened).
- **Current?** Yes. One quarter can swing with tax and payment dates.
- **Find on page:** "Their operating cash flow was $199 billion" ; "on track to overtake operating cash flow"

#### C3. How a tech giant can fund a data center without showing the debt
- **Track:** status: current | by: Bank for International Settlements (Egemen Eren, Ingomar Krohn, Karamfil Todorov) | from: expert | published: 2026-03-16 | checked: 2026-12-28 | shelf: 365d | about: finance, investment, data-centers
- **What it says:** A separate company is set up to own the data center. It borrows, often from private lenders, and the tech giant signs a lease and sometimes a guarantee. The borrowing sits in the separate company's accounts, yet lenders rely on the giant's promise to pay. The authors call this shadow borrowing: owed much like debt, but mostly kept off the giant's own accounts. It ties the tech giants more closely to private lenders and insurers, which could spread trouble between them.
- **Source:** Financing the AI infrastructure boom: on- and off-balance sheet borrowing, https://www.bis.org/publ/qtrpdf/r_qt2603u.htm. Read in full.
- **Kind:** documented. The BIS is the central banks' own bank and does not sell to either side. The views are the authors', not the bank's.
- **Current?** Yes. This explains the mechanism; C4 has the newest sizes.
- **Find on page:** "obligations that are economically akin to debt"

#### C4. Signed leases that have not started reach $1.2 trillion, and over a sixth of AI debt cannot be traced to a holder
- **Track:** status: current | by: Bank for International Settlements (Ulf Lewrick, Christian Schmieder, Tomas Stastny) | from: expert | published: 2026-12-16 | checked: 2026-12-28 | shelf: 365d | about: finance, investment, data-centers
- **What it says:** Leases that the five largest cloud firms have signed but not begun rose from about $150 billion at the end of 2023 to $1.2 trillion, more than double their reported debt. Separately, the authors count AI-related debt of about $1.2 trillion at the end of 2025 and $1.5 trillion by mid-2026, not including leases. Of the 2025 total, banks and private credit held about 30%, insurers 18% and funds 16%. Another 18%, all bonds of non-US borrowers, could not be linked to any holder. In a bust like 2000's, US life insurers would first lose about $14 billion on this debt, or 2% of their capital, though one in ten would lose over 7%. The authors say these first losses alone do not point to a threat to the whole system, but that this depends on how much more is borrowed.
- **Source:** Who is funding the AI build-out and who bears the risk?, BIS Bulletin 143, https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk.pdf. Read in full.
- **Kind:** measured. Staff views, not the BIS's. Only about half the debt was traced directly and a third was estimated. The loss test covers only US insurers, leaves out knock-on effects and could be far too low. Moody's, quoted in BIS Bulletin 140, had $1.2 trillion for all leases in mid-2026, of which $820 billion had not begun; the dates and counting differ.
- **Current?** Yes, the newest map available.
- **Find on page:** "to roughly $1.2 trillion in their latest filings" ; "more than a sixth cannot be traced"

#### C5. Even the giants began selling new shares to pay for AI
- **Track:** status: current | by: Al Jazeera (John Power); Stock Analysis | from: outside | published: 2026-12-14 | checked: 2026-12-28 | shelf: 120d | about: funding, investment, google, finance
- **What it says:** In June Alphabet said it would sell $80 billion of shares for AI infrastructure, later raised to about $85 billion, including $10 billion to Berkshire Hathaway. Oracle raised $20 billion from shares and bonds in the quarter to November. In that quarter it used up $24.4 billion more cash than its business produced, partly because data centers were finished early, while revenue grew 38% to $22.1 billion. Its signed future orders slipped from $664 billion to $638 billion. Oracle says it is now funded through fiscal 2030, apart from refinancing old debt. New shares spread the risk to owners and add no debt.
- **Source:** Google parent Alphabet to sell $80bn in stock, https://www.aljazeera.com/economy/2026/6/2/google-parent-alphabet-to-sell-80bn-in-stock-to-fund-ai-plans; Oracle revenue grows 38%, https://stockanalysis.com/news/orcl-q2-fy2027-earnings-beat. Both read in full; Oracle's own release would not open.
- **Kind:** reported. From company announcements. The $85 billion is from The Next Web (3 June), https://thenextweb.com/news/alphabet-just-raised-85-billion-for-ai-smashing-the-largest-equity-offering-in-history, which says about half was to be sold the following quarter. Semafor called it Alphabet's first straight share sale since 2005.
- **Current?** Yes. Whether Alphabet has finished its sale was not checked.
- **Find on page:** "$10bn of stock to Berkshire Hathaway" ; "backlog slips from $664B to $638B"

#### C6. AI firms fund one another heavily, often alongside a sale
- **Track:** status: current | by: Bank for International Settlements (Jon Frost and others) | from: expert | published: 2026-10-01 | checked: 2026-12-28 | shelf: 365d | about: finance, investment, funding, nvidia
- **What it says:** From 2021 to 2025, 55% of the value of investment deals in the largest AI firms, including takeovers and loans, came from other AI firms. In deals between AI firms, 16% by number and 46% by value also involved the two trading with each other. In 64% of those, a supplier put money into its own customer. That can be sensible, since it helps a buyer grow. It can also make demand look stronger than it is, and spread trouble if one firm fails.
- **Source:** Circular relationships among AI firms, BIS Bulletin 137, https://www.bis.org/publications/bulletin-137-circular-relationships-among-ai-firms.pdf. Takeaways, definitions and main results read.
- **Kind:** measured. A deal counts at full value if the firms traded at any time in the period, so 46% is closer to a ceiling than to money going round in a circle.
- **Current?** Yes, but the data ends in 2025. For Nvidia's guarantees see `AI chips and the supply chain.md` F3.
- **Find on page:** "46.4% (by deal value) also involved commercial"

#### C7. A Columbia economist puts a US build-out of 188 gigawatts at nearly $9 trillion by 2032, with most of the expansion borrowed
- **Track:** status: current | by: Columbia Business School (Stijn Van Nieuwerburgh, with Zijin Su) | from: expert | published: 2026-11 | checked: 2026-12-28 | shelf: 365d | about: finance, investment, data-centers, forecasts
- **What it says:** Building 188 gigawatts of US data centers by 2032 would cost nearly $9 trillion, or 3.2% of GDP a year from 2025. He puts one gigawatt of AI campus at about $41 billion; the abstract does not explain why 188 of those comes to less than the total. A gigawatt is roughly one large nuclear reactor's output. A second paper finds that owners' own money protects lenders well today, though risks are concentrated. In its model debt pays for nearly 60% of the expansion. If AI proves much less productive than hoped, losses reach $16.8 trillion, shared by shareholders and lenders.
- **Source:** Financing the AI Buildout, https://www.nber.org/papers/w35865; Clouds of Credit, https://www.nber.org/papers/w36032. Abstracts only.
- **Kind:** opinion. A projection, and many announced sites are never built (`AI chips and the supply chain.md` F1). The $16.8 trillion is one modelled bad case, not a forecast.
- **Current?** Yes. Recent working papers; the first is due in the Brookings Papers on Economic Activity.
- **Find on page:** "would require total investment of" ; "losses reach $16.8 trillion"

#### C8. Bond markets took the borrowing calmly up to October, but good and bad booms look alike early on
- **Track:** status: current | by: Bank for International Settlements (Mathias Drehmann, Egemen Eren) | from: expert | published: 2026-10-27 | checked: 2026-12-28 | shelf: 120d | about: finance, investment, meta
- **What it says:** Hyperscalers sold $222 billion of bonds in 2026 up to September. On days with AI-financing news, the effect on other borrowers' costs was small and brief, but the authors warn that continued borrowing at this pace could change that. Investors did charge more for complicated deals: in October 2025 the bonds behind Meta's Hyperion site paid 2.25 points over US government debt, against about 0.9 for Meta's own two weeks later. The authors stress that credit booms which end well and those which end badly are hard to tell apart while they are happening.
- **Source:** Building AI on credit: structures and spillovers, BIS Bulletin 140, https://www.bis.org/publications/bulletin-140-building-ai-credit-structures-and-spillovers.pdf. Takeaways and opening sections read.
- **Kind:** measured. The bond data ends before most of the autumn fall.
- **Current?** The mechanism holds. For December's prices see F3.
- **Find on page:** "spillovers to US Treasury and investment-grade bond"

#### C9. AI took about two-thirds of the world's venture money in the third quarter
- **Track:** status: current | by: Crunchbase, reported by IBTimes (Hillary Remy) | from: outside | published: 2026-11-10 | checked: 2026-12-28 | shelf: 120d | about: startups, funding, investment
- **What it says:** Investors put $159 billion into startups worldwide, of which $102 billion (64%) went to AI firms. Total funding was 25% below the second quarter, and AI's share eased from the two quarters before it. A record 27 companies raised $1 billion or more, together taking around a third of the money.
- **Source:** AI is taking almost two thirds of all venture funding, https://www.ibtimes.com/ai-startups-global-venture-funding-q3-2026-3809588. Read in full.
- **Kind:** measured. "AI startup" is a loose label, and founders have reason to claim it.
- **Current?** Yes until fourth-quarter figures, due in January 2027.
- **Find on page:** "adds up to $102 billion of $159 billion"

### D. Can revenue catch up?

#### D1. Goldman: about $300 billion a year of AI revenue for the clouds to break even
- **Track:** status: disputed | by: Goldman Sachs (Ryan Hammond and others) | from: outside | published: 2026-09-24 | checked: 2026-12-28 | shelf: 120d | about: investment, finance, business, forecasts | see: D2, D3
- **What it says:** To cover wear and running costs on one average year of AI spending in 2026 and 2027, the big clouds need about $300 billion a year of AI revenue within a few years. Counting both years' equipment, or earlier years', would need more. In the second quarter their cloud sales ran only about $70 billion a year above the old trend, though that gap had been roughly doubling in recent quarters. For good returns to both the clouds and the firms selling AI applications, users would have to spend about $1 trillion a year on AI applications; the whole world spends about $1.5 trillion on software. Three of the firms hold $1.7 trillion of signed orders. Goldman adds that use must grow faster than token prices fall for the spending to keep rising.
- **Source:** AI capex, required revenues, and what's priced in the AI trade, https://www.gspublishing.com/content/research/en/reports/2026/09/24/17991761-4354-496a-bf3a-26b281c829fc.html. Read in full.
- **Kind:** opinion. A bank that recommends some of these shares. The answer depends on assumed equipment lifetimes and profit margins.
- **Current?** Written before the autumn fall, and disputed by those who set the bar higher.
- **Find on page:** "roughly $300 billion in the next few years" ; "roughly $1 trillion annually on AI applications"

#### D2. Capital Economics and Gartner put the bar in the trillions
- **Track:** status: disputed | by: Capital Economics (Neil Shearing); Gartner, reported by Fortune | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: investment, finance, business, forecasts | see: D1
- **What it says:** Capital Economics expects over $5 trillion of AI investment by the end of the decade, and says it needs $1.7 to $1.9 trillion of extra revenue every year, against about $150 billion now. Gartner uses a running total: data-center owners need $8.5 trillion by the end of the decade for a 12% return, when at most $3.6 trillion of AI revenue might reach them. It warns that over $3.5 trillion of spending could be exposed to write-downs by the end of 2030 if spending keeps its pace, and predicts that more than 80% of neoclouds will stop being independent by then.
- **Source:** The beginning of the end?, https://www.capitaleconomics.com/pdf/92688/download; Gartner in Fortune, https://fortune.com/2026/10/21/ai-boom-5-trillion-paying-itself-data-centers/. Both read in full; Gartner's report was not opened.
- **Kind:** opinion. Two forecasts by firms that sell research. Gartner's depends on spending plans being carried out.
- **Current?** Yes as positions held. Do not add a yearly figure to a running total.
- **Find on page:** "$1.7 trillion to $1.9 trillion in" ; "leaving a $4.9 trillion gap"

#### D3. Sequoia's David Cahn: 2026's equipment must earn $1.5 trillion over its life
- **Track:** status: disputed | by: Sequoia Capital (David Cahn) | from: outside | published: 2026-07-08 | checked: 2026-12-28 | shelf: 120d | about: investment, business, chips | see: D1
- **What it says:** Cahn doubles the year's roughly $750 billion of capital spending, to leave a 50% margin for the cloud company and the AI company between them. That gives $1.5 trillion of customer revenue over the equipment's life. The same sum gave $200 billion in 2023, $600 billion in 2024 and $840 billion in 2025. Adding up every year since ChatGPT gives $3 trillion.
- **Source:** AI's $1.5T Question, https://dcahn.substack.com/p/ais-15t-question; AI's $600B Question, https://sequoiacap.com/article/ais-600b-question. Both read in full.
- **Kind:** opinion. Rough arithmetic by an investor in AI companies, useful mainly because the same method has been repeated each year. TechCrunch misreported it, treating $1.5 trillion as the spending and $3 trillion as what that must earn.
- **Current?** Yes. The next update would normally come in mid-2027.
- **Find on page:** "It is now AI’s $1.5T question"

#### D4. In early 2026 AI sales passed the yearly wear on data centers, but only just
- **Track:** status: current | by: Exponential View, reported by Bloomberg | from: outside | published: 2026-07-16 | checked: 2026-12-28 | shelf: 120d | about: business, finance, data-centers
- **What it says:** Outside China, cloud companies and neoclouds sold about $25 billion of AI services in the first quarter of 2026. The estimated loss in value of their AI equipment (depreciation) was $21 billion. It was the second quarter in a row that sales came out ahead. Depreciation is only one cost: power, staff and interest come on top.
- **Source:** AI Sales Start to Justify Data Center Spending, https://news.bgov.com/artificial-intelligence/ai-demand-begins-to-justify-massive-cost-of-data-center-buildout. Free opening only.
- **Kind:** measured. An outside estimate by a newsletter that has argued against the bubble view. It depends on how long chips are assumed to last.
- **Current?** Yes, but depreciation will jump as 2026's equipment is switched on.
- **Find on page:** "exceeding the industry’s estimated $21 billion"

### E. History and tests for a bubble

#### E1. After an industry's shares double fast, a crash is about as likely as not
- **Track:** status: current | by: Harvard (Robin Greenwood, Andrei Shleifer, Yang You) | from: expert | published: 2016-11 | checked: 2026-12-28 | shelf: never | about: finance, history
- **What it says:** The authors studied 41 cases since 1928 in which a US industry's shares at least doubled in two years, and beat the market by as much. A crash here means a fall of 40% or more within the next two years. Its chance was 19% after a 50% rise, 54% after 100% and 81% after 150%. Average later returns after a doubling were not especially bad, because some booms went on; after rises of 125% or more they turned negative. So a run-up alone warns of a crash but does not say whether or when. The authors do find that other signs, such as volatility and new share sales, help to tell which booms will crash.
- **Source:** Bubbles for Fama, https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf, introduction. The November 2016 draft; the version published in 2019 was not opened.
- **Kind:** measured. Only 41 cases, and 16 at the highest cut-off.
- **Current?** Yes, a historical base rate. It does not test AI shares.
- **Find on page:** "the probability of a crash rises to 81%"

#### E2. Railways and telecoms: a useful technology, overbuilt on demand forecasts nobody checked
- **Track:** status: history | by: Andrew Odlyzko (University of Minnesota) | from: expert | published: 2010-01 | checked: 2026-12-28 | shelf: never | about: history, investment, finance
- **What it says:** In Britain in the 1840s, railway investors ignored available evidence that there would not be enough traffic to pay the returns they expected. Shares slid for years while the building went on. In US long-distance telecoms, Odlyzko puts the growth in fiber capacity from 1997 to 2001 at about 500 times and in demand at about 4 times. Planners had repeated the claim that internet traffic doubled every three months, when it was doubling about once a year.
- **Source:** Collective hallucinations and inefficient markets, https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf; What caused the telecom crash (undated slides), https://www-users.cse.umn.edu/~odlyzko/talks/isscc-telecom-crash.pdf. First: abstract, introduction and conclusions. Second in full.
- **Kind:** measured. Historical research by a mathematician who followed internet traffic at the time.
- **Current?** History. AI differs in one way that matters: in 2026 the sellers said their computing was sold out, not idle (G1). The lesson is to check the growth claim itself.
- **Find on page:** "there would not be enough demand for railway transport" ; "Actual demand growth: around 4x"

#### E3. Carlota Perez says a crash usually comes before a technology's golden age
- **Track:** status: current | by: Carlota Perez, reported by the Financial Times | from: expert | published: 2025-08-23 | checked: 2026-12-28 | shelf: 365d | about: history, economy, investment
- **What it says:** Perez, a historian of technology, sees each great wave as an investment frenzy, then a crash, then a long period of wide benefit once governments and firms adapt. She says she has not seen a golden age come without a crash. She counts AI as part of the computing revolution that began in the 1970s, not a new wave of its own.
- **Source:** Before the golden age of AI must come the crash, https://www.irishtimes.com/business/2025/08/23/brace-for-a-crash-before-the-golden-age-of-ai. Read in full.
- **Kind:** opinion. A theory drawn from about five cases. It gives no dates.
- **Current?** Yes as her view, given before the 2026 boom and fall.
- **Find on page:** "not seen a golden age happening without a crash"

#### E4. A race for one big prize leads firms to overinvest even when each acts sensibly
- **Track:** status: current | by: Bank for International Settlements (Phurichai Rungcharoenkitkul) | from: expert | published: 2026-07-14 | checked: 2026-12-28 | shelf: 365d | about: investment, finance, economy
- **What it says:** In this model a few firms compete for a market in which the leader takes most of the profit. Each spends to raise its own chance of winning, and the spending of the others cancels much of it out. Total investment comes out at about 1.5 times the level best for society, or about 3 times if customers are less willing to buy more as prices fall. No one has to be foolish for this to happen.
- **Source:** The AI investment race, BIS Working Paper 1367, https://www.bis.org/publications/working-paper-1367-ai-investment-race. Summary and abstract only.
- **Kind:** opinion. A theoretical model fitted to company accounts and announced deals, not a direct measurement of waste. The author's view, not the BIS's.
- **Current?** Yes as an argument.
- **Find on page:** "over-investment of around 1.5 times the efficient level"

#### E5. After the fall, shares looked dear against history but not as extreme as in 2000
- **Track:** status: current | by: Peterson Institute (Jason Furman) | from: expert | published: 2026-12 | checked: 2026-12-28 | shelf: 30d | about: finance, history, nvidia
- **What it says:** On 11 December the US market cost 16.6 times the next year's expected profits, against 24 to 25 times in 1999 and 2000. Nvidia cost 14 times its past year's profits; Cisco, a star of the dot-com bubble, had traded at 213 times. A slower measure that averages ten years of profits stood at 37, near the 2000 peak of 44. The first measure is only comforting if profit forecasts, which now assume AI pays off, prove right.
- **Source:** What If the AI Boom Is a Bubble and It Bursts?, https://www.piie.com/sites/default/files/2026-12/wp26-20.pdf. Summary, introduction and market sections read.
- **Kind:** measured. By an economist with no stated stake. He says the paper was written with heavy use of Claude.
- **Current?** Prices to 11 December; the market has risen since (F1).
- **Find on page:** "next 12 months is 16.6"

#### E6. Exponential View's five gauges read "no bubble" in June 2026
- **Track:** status: disputed | by: Exponential View (Azeem Azhar, Nathan Warren) | from: expert | published: 2025-09-17 | checked: 2026-12-28 | shelf: 120d | about: investment, finance, history | see: G2, G3
- **What it says:** The authors call something a bubble only if share values halve and stay down for at least five years, and investment in the technology also falls by about half. By that test the autumn of 2026 does not yet count. Their first gauge compares spending with GDP: over 2% was red. They put US AI data centers at 0.9% in 2025, against about 4% for railways in 1872.
- **Source:** Is AI a bubble?, https://www.exponentialview.co/p/is-ai-a-bubble. Free part only, up to the first gauge; last updated 1 June 2026.
- **Kind:** opinion. A newsletter with an optimistic record on AI. The cut-offs are its own.
- **Current?** Not updated since the fall. The BIS put hyperscaler spending near 2.5% of US GDP in 2026 (Bulletin 140), which would be red on the original first gauge. That is this file's comparison, and it counts more than AI, worldwide.
- **Find on page:** "still no bubble" ; "50% drawdown from the peak"

### F. The autumn 2026 sell-off

#### F1. AI shares lost about a quarter in two months; by Christmas the wider market had recovered much of its own fall
- **Track:** status: current | by: Christian Science Monitor; The Motley Fool (Jeremy Bowman); Newser with the Associated Press | from: outside | published: 2026-12-24 | checked: 2026-12-28 | shelf: 30d | about: investment, finance, nvidia
- **What it says:** By 15 December AI stocks had lost about a quarter of their value in two months, and the Dow and Nasdaq had given up the year's gains. On 16 December fourteen leading AI names were 44% below their own peaks on average: Nvidia 50%, Oracle 67%, CoreWeave 78%, Microsoft 24%. The S&P 500 had been nearly 12% below its record. The main indexes then had two winning weeks, helped by AI data-center stocks. On 24 December the S&P 500 was within 5% of its record, and the day before it had been up 7.8% for the year. Nvidia, at about $142, was still roughly 40% below its high. The next worry named was a bill, passed by Congress and awaiting the president, to limit sales of advanced chips to China.
- **Source:** https://www.csmonitor.com/Business/2026/1216/ai-economy-growth-layoffs-2027; https://www.fool.com/investing/2026/12/16/ai-stocks-have-plunged-did-the-ai-bubble-already-pop-here-s-what-it-means-for-investors/; Indexes wrap up winning week, https://www.newser.com/story/402269/indexes-wrap-up-winning-week.html. All read. Nvidia's 24 December price and yearly high are from the Motley Fool page. Year-to-date figure from the Associated Press, https://abcnews.com/Business/wireStory/major-us-stock-indexes-fared-wednesday-12232026-139154854.
- **Kind:** reported. The figures use different baskets and start dates. The 44% average takes each share's own peak and gives small, risky firms the same weight as giants. Furman dates the S&P 500's low to 20 November; Newser puts a similar low in mid-December.
- **Current?** As of the 24 December close. Look again before quoting any price.
- **Find on page:** "eroded a quarter of their value" ; "down 44% from their peaks" ; "pulled back within 5% of its all-time high"

#### F2. No single event caused it: earnings, expected regulation and doubts about paying for it all
- **Track:** status: current | by: Bank of England; Capital Economics (Neil Shearing); 24/7 Wall St. | from: outside | published: 2026-11-26 | checked: 2026-12-28 | shelf: 120d | about: investment, finance, regulation, openai
- **What it says:** Chip shares had peaked in June and were down about 35% by early November. The Bank of England lists disappointing company results, and the expectation of AI rules and data-center limits after the US midterm elections. Behind both it sees worry about the size, speed and cost of the investment. On 3 December the Wall Street Journal reported that OpenAI's annualized revenue was about $50 billion in November, nearly 20% short of its own target, and technology-share futures fell the next morning. Rising interest rates hurt too: the Federal Reserve had raised them twice in three months.
- **Source:** Financial Stability Report, November 2026, https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026; https://www.capitaleconomics.com/pdf/92688/download; https://247wallst.com/investing/2026/12/04/stock-market-today-openais-big-whiff-rattles-tech-stocks/. Relevant parts read; the Journal was not opened. Interest rates from the Christian Science Monitor article in F1.
- **Kind:** opinion. Explanations of why markets moved are informed guesses.
- **Current?** Yes. The day-by-day events are in `AI in 2026 month by month.md` F4.
- **Find on page:** "scale, pace and cost of AI-related investment" ; "has since fallen" ; "nearly 20% below internal expectations"

#### F3. Lenders now charge the weakest AI borrowers heavily, while ordinary company credit stays calm
- **Track:** status: current | by: Peterson Institute (Jason Furman) | from: expert | published: 2026-12 | checked: 2026-12-28 | shelf: 30d | about: finance, investment, data-centers
- **What it says:** CoreWeave's bonds, issued at 9.6%, recently traded at a yield of about 15%. Insuring its debt against default cost about 12% of the amount per year. For Oracle the cost was about 3%, roughly four times a year earlier. Furman takes this as a good sign, since crises tend to start where risk is ignored. Yet the extra interest that companies in general pay over the US government was only about 1 point, low by past standards. The five biggest spenders now borrow to cover about a third of their capital spending, up from 9% in 2024.
- **Source:** What If the AI Boom Is a Bubble and It Bursts?, https://www.piie.com/sites/default/files/2026-12/wp26-20.pdf. Summary and credit sections read.
- **Kind:** measured. Market prices collected by the author, some from press reports.
- **Current?** Early to mid-December. Prices like these move daily.
- **Find on page:** "Insurance against CoreWeave default costs about 12 percent" ; "roughly four times what it cost a year ago"

#### F4. Central banks now name AI financing as a risk to financial stability
- **Track:** status: current | by: Bank of England; Federal Reserve | from: outside | published: 2026-11-26 | checked: 2026-12-28 | shelf: 120d | about: finance, investment, economy, data-centers
- **What it says:** The Bank of England estimates that hyperscalers owe or have promised just over $4 trillion, counting debt and contracts outside their accounts. AI-related firms make up slightly over half the value of the S&P 500. In the Federal Reserve's autumn survey of 23 market contacts, AI was the risk named most often. The Bank also says that an orderly rise in risky borrowers' costs can be healthy, but that links between markets could make it disorderly.
- **Source:** https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026, section 1.4; Federal Reserve Financial Stability Report, https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf, box 5.1. Those parts read.
- **Kind:** documented. The $4 trillion is the Bank's internal estimate, with no breakdown. The survey shows what contacts said, not the Fed's own view.
- **Current?** Yes, the latest report from each.
- **Find on page:** "just over $4 trillion" ; "AI was the top-cited risk"

### G. The arguments, and what a bust would do

#### G1. Ben Thompson: agents mean this is not a bubble
- **Track:** status: disputed | by: Stratechery (Ben Thompson) | from: expert | published: 2026-03-16 | checked: 2026-12-28 | shelf: 120d | about: agents, investment, compute, business | see: G2, G3
- **What it says:** Thompson had thought AI was a bubble, though a useful one. He changed his mind because agents turn AI into something that finishes work by itself. That uses far more computing, and it lets a few determined people create demand without waiting for everyone to learn new habits. He adds that the biggest spenders say they cannot meet the demand they already have.
- **Source:** Agents Over Bubbles, https://stratechery.com/2026/agents-over-bubbles/; The 2026 Stratechery Year in Review, https://stratechery.com/2026/the-2026-stratechery-year-in-review/. Read.
- **Kind:** opinion. By a respected business analyst. The shortage claim comes from the sellers.
- **Current?** Argued in March, before spending flattened (B5) and shares fell. His review of 21 December summarizes the article; it is not a fresh argument.
- **Find on page:** "I don’t think we’re in a bubble" ; "I no longer believe we’re in a bubble"

#### G2. Ed Zitron: outside two labs there is little demand, and no way to fund the rest
- **Track:** status: disputed | by: Ed Zitron | from: outside | published: 2026-12-23 | checked: 2026-12-28 | shelf: 30d | about: investment, compute, data-centers, openai, anthropic-company | see: G1
- **What it says:** Zitron counts about $23 billion a year of demand for AI computing apart from OpenAI and Anthropic, and thinks even that is too high. Citing unnamed analysts, he says the two labs supply 70% or more of hyperscalers' AI revenue, while the data centers planned for the next four years would need about $770 billion a year. He calls a glut of chips inevitable and expects 2027 to expose it.
- **Source:** The 2026 Hater's Guide To The AI Bubble, https://www.wheresyoured.at/the-2026-haters-guide-to-the-ai-bubble/. Sections on demand, overbuilding, tokens and the ending read.
- **Kind:** opinion. A long-standing critic who sells subscriptions. The demand figure is his own sum. He says AI's share of business spending has been flat since July, but Ramp's page shows a rise in November (B5).
- **Current?** Yes, the newest full bear case. Ramp raises a related worry, that 1% of businesses supply most of the two labs' revenue from its customers (B5).
- **Find on page:** "barely $23 billion in annual AI compute demand"

#### G3. Gary Marcus: Anthropic's growth has already levelled out as cheap rivals catch up
- **Track:** status: disputed | by: Gary Marcus | from: expert | published: 2026-11-18 | checked: 2026-12-28 | shelf: 120d | about: business, pricing, chinese-labs, anthropic-company, open-weights | see: G1
- **What it says:** Marcus says few exponentials last, and that Anthropic's second quarter of 2026 was a special moment, not a trend. Chinese models have caught up enough to give buyers a choice, and customers now watch what they spend. He points out that in September 2025 he called the market's reaction to Oracle's deal with OpenAI "peak bubble", and that Oracle has since fallen by two-thirds.
- **Source:** Is Anthropic's IPO a bad bet?, https://garymarcus.substack.com/p/is-anthropics-ipo-a-bad-bet-both, and Nine predictions for 2027, https://garymarcus.substack.com/p/nine-predictions-for-2027-from-a, both in the feed https://garymarcus.substack.com/feed. Free openings only.
- **Kind:** opinion. A cognitive scientist, not a financial analyst, who also asks readers on moral grounds not to buy Anthropic's shares.
- **Current?** Yes as his view. Anthropic's shares have risen well above their offer price (`Anthropic the company.md` C5), which he calls an anomaly.
- **Find on page:** "the revenue rocket is no longer accelerating" ; "Oracle has fallen two thirds"

#### G4. Furman: a bust would slow the US economy but probably not cause a recession
- **Track:** status: current | by: Peterson Institute and Harvard (Jason Furman) | from: expert | published: 2026-12 | checked: 2026-12-28 | shelf: 365d | about: economy, investment, finance, forecasts
- **What it says:** If building stopped growing and shares fell 25%, Furman estimates US growth of about 1% the next year, not 2%, and unemployment about 0.9 points higher after two years. Ending the build-out itself costs only about 0.4 points, because most equipment is imported and few jobs depend on it. Those totals include some financial stress and the Federal Reserve cutting interest rates. Lenders are far less stretched than in 2007. A bust is not his main forecast. He sees the biggest threat to AI profits in competition that keeps prices close to cost.
- **Source:** What If the AI Boom Is a Bubble and It Bursts?, https://www.piie.com/sites/default/files/2026-12/wp26-20.pdf. Summary, introduction and main results read.
- **Kind:** opinion. A model's answer to a chosen scenario. A deeper fall in shares or a banking problem would be worse, and Taiwan and other suppliers would be hit harder than the US.
- **Current?** Yes, data to 11 December. Capital Economics also expects no recession; Goldman had raised its odds of one from 15% to 20% (Christian Science Monitor).
- **Find on page:** "a significant slowdown but not a recession"

#### G5. AI building adds less to US growth than it seems, because most of the equipment is imported
- **Track:** status: current | by: Federal Reserve Board staff; Peterson Institute (Jason Furman) | from: expert | published: 2026-07-17 | checked: 2026-12-28 | shelf: 365d | about: economy, investment, data-centers
- **What it says:** Investment counts toward GDP, but imports are subtracted. Fed staff show that in some quarters imported chips and servers cancel much of the apparent boost. Furman assumes 75% is imported and finds the build-out has raised US GDP by about 0.3%, or 0.6% with stock-market gains. Others say more: Capital Economics credits AI spending and share gains with a quarter to a third of the past year's growth.
- **Source:** The AI Buildout and the Economy (FEDS Notes), https://www.federalreserve.gov/econres/notes/feds-notes/the-ai-buildout-and-the-economy-publicly-available-data-to-assess-ais-impact-20260717.html; https://www.piie.com/sites/default/files/2026-12/wp26-20.pdf. Investment section and appendix; summary and introduction.
- **Kind:** measured. The import share is an estimate, since trade data does not label goods as AI. A change in the level of GDP and a share of its growth are different measures.
- **Current?** Yes. Effects on productivity and jobs are in `Jobs, wages and the economy.md`.
- **Find on page:** "offsets much of the gross investment" ; "by only about 0.3 percent"

## Not covered

- **Fourth-quarter results.** The big clouds report around the end of January 2027. That is the first real test of whether the third-quarter cash gap was a one-off.
- **OpenAI's audited accounts.** Its filing is still confidential, so every OpenAI figure here is second-hand.
- **Profit on AI by itself.** No hyperscaler publishes what its AI business earns after costs.
- **China.** How Chinese labs and clouds pay for their build-out was not researched beyond two labs' costs (A3).
- **Paywalled originals.** Stories by The Economist, Bloomberg, the Wall Street Journal and The Information, and Gartner's report, were read through other outlets. NBER papers were read as abstracts.
- **Who holds the untraced sixth of AI debt.** It is bonds of non-US borrowers; no source found says who owns them (C4).
- **Smaller firms' failures.** No count was found of AI startups or neoclouds that closed or were sold cheaply in 2026.
