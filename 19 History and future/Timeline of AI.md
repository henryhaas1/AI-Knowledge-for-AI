# Timeline of AI
Where AI came from, from the 1940s to the end of 2025: ideas, slumps, breakthroughs, people and dates. Everything from 2026 is in `AI in 2026 month by month.md`. How the methods work is in folder 10, and each lab's own history is in folder 13; this file points there instead of repeating them.

## In short
As of 2026-12-28.

- **Many of the basic parts are old; the scale is new.** The artificial neuron dates from 1943, and the training method (backpropagation) was published in 1970 and made famous in 1986 (A1, C1). What changed most was data and computing, though newer designs such as the Transformer mattered too (D4). The computing used to train notable models doubled about every 20 months until 2010, then about every 6 up to 2022 (D1, D3).
- **Two camps took turns.** One wrote rules and facts by hand. The other let machines learn from examples. Hand-written knowledge led from the 1960s to the 1980s (A4, B6). Learning from data began to take over language research around 1988, and won the main photo-recognition contest in 2012 (C2, D2).
- **What it achieved, in order.** Checkers learned from play (1959), the world chess champion beaten (1997), driverless cars across a desert (2005), photo recognition (2012), Go (2016), then programs that write and code (2020 to 2025) (A5, C4, C5, D2, D6, E1, E7). In 2025 Google's model also earned a gold-level score at the maths olympiad for school students (`Reasoning models and thinking time.md`, H1).
- **AI has gone bust before, and how often is disputed.** Everyone accepts a slump after the expert-system bubble of the 1980s (B7). A historian argues that the often-quoted "first AI winter" of the 1970s never happened, because membership of the main US interest group and mentions of AI in books both kept growing (B4, B5).
- **Winning a famous contest does not prove usefulness.** AlexNet's 2012 win did open a new era (D2). But IBM's Watson won a quiz show in 2011, and many of its medical projects then came to little (C6).
- **Some of the field's best-known dates were badly wrong, even when the thing itself came true later.** The 1955 founders hoped for a significant advance in one summer (A3). In 1957 Herbert Simon gave computers ten years to win the chess title; it took forty (A6). Treat a confident date as an opinion.
- **ChatGPT changed who used AI more than what it could do.** It was a chat version of an existing kind of model, released free on 30 November 2022 (E2). Warnings, a summit and the EU's broad AI law followed within two years (E3, E4).
- **2025 was the year of reasoning and coding agents.** By Andrej Karpathy's account, training on answers a computer can check became a main stage. Agents that write and run code became useful (E6, E7). Whether that was a leap or a year of coming down to earth is a matter of view (E9).
- **Still argued over:** who deserves credit for deep learning (F1, F2), whether progress is one smooth curve or a series of eras (F3, F4), and whether today's boom will end like earlier ones (F5).
- **What to do with this.** Check the next table before repeating a well-known story. When someone says "this is just like the last AI winter" or "this time is different", ask which evidence they mean: funding, number of researchers, public talk or measured ability. They have not moved together (B5, B7).

## Common stories to correct

| Often said | Better | See |
|---|---|---|
| "AI collapsed in the 1970s" | Disputed. A few big labs felt cuts, but membership of the main US interest group nearly tripled from 1973 to 1978 | B4, B5 |
| "One 1969 book killed neural networks" | Disputed. One historian finds the leading projects already in trouble by the mid-1960s, partly because the authors' arguments were circulating before the book | B1, B2 |
| "Hinton invented backpropagation in 1986" | He and two colleagues made it famous; it was published in 1970 | C1 |
| "ELIZA was a therapist program" | The therapist was one script of several | A7 |
| "XCON saved its maker $40 million over six years" | Accounts differ. The maker claimed over $40 million a year, for XCON and a related system together | B6 |
| "AI has passed the Turing test" | One 2025 study says so, only when the model was told to play a character | E10 |
| "DeepSeek built its model for $5.6 million" | That was one final training run of the base model | `Chinese AI labs.md`, B1 |
| "AI coding scores hit nearly 100% in 2025" | On a test later found to be faulty and leaked | E8 |

## The years by date

| Date | Event | See |
|---|---|---|
| 1943 | McCulloch and Pitts describe an artificial neuron | A1 |
| 1950 | Turing proposes a conversation test | A2 |
| 1955-56 | McCarthy, Minsky, Rochester and Shannon propose the Dartmouth workshop and the name "artificial intelligence"; Newell and Simon devise the Logic Theorist | A3, A4 |
| 1957 | Rosenblatt's perceptron; Simon's ten-year predictions | A1, A6 |
| 1959 | Samuel's checkers program learns to beat him | A5 |
| 1966 | ELIZA; the ALPAC report leads to the end of most US money for machine translation | A7, A8 |
| 1969 | Minsky and Papert's *Perceptrons* | B1, B2 |
| 1970 | Linnainmaa publishes modern backpropagation | C1 |
| 1973 | The Lighthill report criticizes British AI | B3 |
| 1981-83 | Japan's Fifth Generation project; the US answers with military money | B6 |
| 1986 | Rumelhart, Hinton and Williams popularize backpropagation | C1 |
| 1987 | Market for specialist AI computers collapses; US drops its robot vehicle | B7 |
| 1988 | IBM's statistical translation paper is scorned by a reviewer, yet appears at that year's conference | C2 |
| 1997 | Deep Blue beats Kasparov; LSTM networks | C3, C4 |
| 2005 | Five driverless vehicles finish a desert race | C5 |
| 2009 | ImageNet, a huge labelled photo collection | D1 |
| 2011 | Watson wins *Jeopardy!* | C6 |
| 2012 | AlexNet wins the ImageNet contest | D2 |
| 2014 | Attention; GANs; Google buys DeepMind | D4, D5; `Google and Google DeepMind.md`, A1 |
| 2016 | AlphaGo beats Lee Sedol | D6 |
| 2017 | The Transformer | D4 |
| 2018-19 | GPT-1 and GPT-2; the deep-learning Turing Award | E1, D7 |
| 2020 | Scaling laws; GPT-3; AlphaFold 2 | `Pretraining, data and scaling laws.md`, B1; E1; `Google and Google DeepMind.md`, I1 |
| 2021 | Former OpenAI staff start Anthropic | `Anthropic the company.md`, A3 |
| Mar 2022 | InstructGPT: people prefer a small model trained on human feedback to an untuned one 100 times its size | `Post-training - RLHF, constitutional AI and reinforcement learning.md`, A1 |
| 22 Aug 2022 | Stable Diffusion is released to the public | D5 |
| 30 Nov 2022 | ChatGPT | E2 |
| Mar 2023 | GPT-4; Claude goes on sale (14th); the pause letter (22nd) | E3; `Claude model history.md`, A2 |
| 1-2 Nov 2023 | Bletchley summit on AI safety | E4 |
| 17 Nov 2023 | OpenAI's board removes Sam Altman, who is back within days | `OpenAI.md`, A2 |
| 1 Aug 2024 | The EU's AI Act enters into force | E4 |
| 12 Sep 2024 | OpenAI's o1, a model trained to reason | `Reasoning models and thinking time.md`, B1 |
| Oct 2024 | Two Nobel prizes for AI work | D7 |
| Jan 2025 | DeepSeek-R1; Stargate (21st); Nvidia loses nearly $600 billion of value in a day (27th) | E5 |
| 24 Feb 2025 | Claude 3.7 Sonnet and the Claude Code preview | E7; `Claude model history.md`, C1 |
| 5 Mar 2025 | Barto and Sutton win the Turing Award | D7 |
| 21 Jul 2025 | Google's gold-level score at the maths olympiad is announced | `Reasoning models and thinking time.md`, H1 |
| 7 Aug 2025 | GPT-5 | E6 |

## Where sources disagree
- **Was there an AI winter in the 1970s?** The usual account says yes, about 1974 to 1980 (B4). Thomas Haigh says no: membership of one AI group and mentions of AI in books both grew (B5). Both can be partly right, because the cuts hit a few famous labs. Counts of researchers, papers and money by country would settle it.
- **What stalled neural networks in the 1960s?** The Nobel committee points to Minsky and Papert's 1969 book (B1). Mikel Olazaran, who interviewed people involved, says much of the damage was done before the book came out, partly by the same two authors' arguments, which were already circulating (B2). Fuller funding records would help; he found them hard to get.
- **Who invented deep learning?** The Turing Award honoured Bengio, Hinton and LeCun (D7). Jürgen Schmidhuber says the key methods came from others, often his own lab (F1). LeCun rejects his claim to world models (F2). Dates of publication are checkable; how much credit goes to inventing a method and how much to making it work is a judgment.
- **One curve or several eras?** Ilya Sutskever sees an age of research, an age of scaling, then research again (F3). Dario Amodei sees one smooth rise under changing moods (F4). Both lead companies betting on their view. Measured gains per unit of computing over several more years would test it.
- **Did learning beat hand-built knowledge?** Rich Sutton says general methods that use more computing have won. Rodney Brooks says human design just moved elsewhere: `Machine learning and neural networks - the basics.md`, G1 to G4. Gary Marcus says rule-based AI is back inside coding agents (F6). Tests of the same model with and without the surrounding code would help.
- **Will this boom end like the others?** Brooks calls it the craziest hype he has seen in fifty years (F5). Amodei points to a decade-long trend (F4). They answer different questions: one is about returns on money, the other about ability.

## Findings

### A. Founding ideas, 1943 to 1969

#### A1. The artificial neuron dates from 1943, and today's networks still use much the same unit
- **Track:** status: history | by: Royal Swedish Academy of Sciences (Nobel Committee for Physics); Rodney Brooks (MIT emeritus) | from: expert | published: 2024-10-08 | checked: 2026-12-28 | shelf: never | about: history, neural-networks, people
- **What it says:** Warren McCulloch and Walter Pitts (1943) described a neuron as a weighted sum of incoming signals that switches an output on or off. Donald Hebb (1949) proposed that a link strengthens when two neurons fire together. Frank Rosenblatt's perceptron (1957) learned to interpret images by adjusting some of its weights. Brooks, a veteran roboticist, says units like these from before 1961 are still the core of modern systems, and that they are extremely crude next to what is now known about real neurons.
- **Source:** Scientific Background to the Nobel Prize in Physics 2024, https://www.nobelprize.org/uploads/2024/11/advanced-physicsprize2024-3.pdf, "Historical background"; Predictions Scorecard, 2026 January 01, https://rodneybrooks.com/predictions-scorecard-2026-january-01/, "Neural Computation". Those sections read.
- **Kind:** documented. Later accounts, not the original papers. The remark about crudeness is Brooks's opinion.
- **Current?** History. How such units work is in `Machine learning and neural networks - the basics.md`, A3.
- **Find on page:** "As early as 1943, Warren McCulloch"; "extraordinarily primitive models of neurons"

#### A2. In 1950 Turing swapped "can machines think?" for a typed conversation test, and suggested teaching a machine like a child
- **Track:** status: history | by: University of Manchester (Alan Turing) | from: expert | published: 1950 | checked: 2026-12-28 | shelf: never | about: history, philosophy, people
- **What it says:** A questioner types to a person and a machine and must say which is which. Turing predicted that in about fifty years an average questioner would have no more than a 70% chance of being right after five minutes. He also proposed building a simple "child" machine and educating it, an early statement of machine learning.
- **Source:** Computing Machinery and Intelligence (Mind 49), https://courses.cs.umbc.edu/471/papers/turing.pdf, sections 1, 6 and 7. A university's copy; read in part.
- **Kind:** opinion. A founding argument and a forecast, not a measurement.
- **Current?** A record. For a modern run of the test, see E10.
- **Find on page:** "70 per cent chance of making the right identification"

#### A3. The name "artificial intelligence" comes from a 1955 proposal that expected real progress in one summer
- **Track:** status: history | by: Dartmouth College, Harvard, IBM and Bell Labs (John McCarthy, Marvin Minsky, Nathaniel Rochester, Claude Shannon) | from: expert | published: 1955-08-31 | checked: 2026-12-28 | shelf: never | about: history, people
- **What it says:** The four asked for a two-month study by ten people in the summer of 1956. Their premise was that every feature of intelligence can be described precisely enough for a machine to imitate it. The list of topics still reads as current: language, networks of neurons, self-improvement, abstraction and creativity. They thought a chosen group could make a significant advance on one or more of these in a summer.
- **Source:** A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence, http://jmc.stanford.edu/articles/dartmouth/dartmouth.pdf. Main text read.
- **Kind:** documented. The organizers' own proposal.
- **Current?** A record. It was a funding request, so its optimism had a purpose.
- **Find on page:** "2 month, 10 man study"

#### A4. The field's founders tied AI to rules and symbols, and neural networks were pushed to the edge for decades
- **Track:** status: history | by: University of Wisconsin-Milwaukee (Thomas Haigh) | from: expert | published: 2023-06 | checked: 2026-12-28 | shelf: never | about: history, people, neural-networks
- **What it says:** Allen Newell and Herbert Simon devised the Logic Theorist over Christmas 1955. It proved logic theorems by searching through possible steps and dropping unpromising ones. Minsky, McCarthy, Newell and Simon founded the three leading US labs (MIT, Stanford, Carnegie Mellon) and won four of the first Turing Awards. They came to favour handling symbols by rules over imitating the brain. Work on networks was cited more through the 1950s and early 1960s, and far less in the 1970s and 1980s. The early methods did well on textbook logic but disappointed on wider problems.
- **Source:** Conjoined Twins: Artificial Intelligence and the Invention of Computer Science (Communications of the ACM), https://zoo.cs.yale.edu/classes/cs200/lectures/AIACMJune2023.pdf. A Yale course's copy; main sections read.
- **Kind:** opinion. A historian's account based on published studies.
- **Current?** A record; networks have since taken the lead (D2).
- **Find on page:** "Newell and I invented a thinking machine"

#### A5. In 1959 a program learned to play better checkers than the man who wrote it
- **Track:** status: history | by: IBM (Arthur Samuel) | from: expert | published: 1959 | checked: 2026-12-28 | shelf: never | about: history, machine-learning, rl, people
- **What it says:** Given the rules, a sense of direction and a rough list of things that might matter, Samuel's program got better than its author after 8 or 10 hours of machine play. He argued that teaching computers by experience should remove much detailed programming. That is the central idea of machine learning, in a paper that uses the term.
- **Source:** Some Studies in Machine Learning Using the Game of Checkers, https://people.csail.mit.edu/brooks/idocs/Samuel.pdf. A scanned copy; abstract and introduction read.
- **Kind:** measured. The author testing his own program, with himself as the yardstick.
- **Current?** A record. The modern descendants are in `Machine learning and neural networks - the basics.md`, F1 and F2.
- **Find on page:** "given only the rules of the game"

#### A6. In 1957 Simon gave computers ten years to become chess champion; it took forty
- **Track:** status: history | by: Quote Investigator, quoting Herbert Simon and Allen Newell | from: outside | published: 2024-04-18 | checked: 2026-12-28 | shelf: never | about: history, forecasts, people
- **What it says:** Simon's 1957 speech, printed in 1958, said that within ten years a computer would win the chess title, prove an important new theorem and write music critics admired, and that most psychology theories would be programs. None happened on time. The chess one came true in 1997 (C4). A leading textbook puts the error down to early programs that shone on simple examples and failed on wider ones.
- **Source:** Prediction About AI Systems, https://quoteinvestigator.com/2024/04/18/ai-prediction/. Read in full. The 1958 paper itself was not opened.
- **Kind:** reported. A careful quotation site that cites the original pages.
- **Current?** A record. For how later forecasters did, see `Experts elsewhere.md`, B1 to B9.
- **Find on page:** "will be the world’s chess champion"

#### A7. ELIZA, the first chatbot, was a platform for many scripted characters, not just the famous therapist
- **Track:** status: history | by: Sarah Ciston, David Berry, Jeff Shrager and others, in IEEE Spectrum | from: expert | published: 2026-07-15 | checked: 2026-12-28 | shelf: never | about: history, companions
- **What it says:** Joseph Weizenbaum described ELIZA in 1966 and was surprised by how much meaning users read into its replies. Researchers have since found his original code in MIT's archives. The therapist was one script, called Doctor. Others covered subjects such as maths, poetry and relativity. Scripts could be edited, and the program kept some memory of the conversation.
- **Source:** The First Chatbot's Multiple Personalities, https://spectrum.ieee.org/eliza-chatbot-source-code. First half read; an extract from the authors' book Inventing ELIZA (MIT Press, 2026).
- **Kind:** documented. The people who studied the code, promoting their book.
- **Current?** New in 2026. It corrects the usual description of a simple pattern-matcher.
- **Find on page:** "was not merely a simple pattern-matching chatbot"

#### A8. A 1966 report ended most US money for machine translation for about twenty years
- **Track:** status: history | by: John Hutchins (historian of machine translation) | from: expert | published: 1996-06 | checked: 2026-12-28 | shelf: never | about: history, funding, government
- **What it says:** The ALPAC committee, set up for the Defense Department, the CIA and the National Science Foundation, found no shortage of translators and no near prospect of useful machine translation. Hutchins says the public took away that the whole idea was hopeless. He faults the committee for concentrating too much on what US scientists and agencies needed, mainly reading Russian. It did suggest work on tools to help human translators. He grants that it was right to doubt the quality of the time, and that a few US projects carried on into the 1970s.
- **Source:** ALPAC: the (in)famous report, https://blog.pangeanic.com/hubfs/ALPAC-1996.pdf. Read in large part. The report itself was not opened.
- **Kind:** opinion. A specialist's summary, sympathetic to the field that lost its money.
- **Current?** A record. An early case of one official review deciding a field's funding.
- **Find on page:** "no immediate or predictable prospect"

### B. Doubt, boom and bust, 1969 to the 1990s

#### B1. The usual story: a 1969 book showed what simple neural networks could not do, and funding dried up
- **Track:** status: disputed | by: Royal Swedish Academy of Sciences (Nobel Committee for Physics) | from: expert | published: 2024-10-08 | checked: 2026-12-28 | shelf: 365d | about: history, neural-networks, funding | see: B2
- **What it says:** Rosenblatt's perceptron adjusted only one layer of its weights. It could not learn some simple patterns, such as "one or the other but not both". Marvin Minsky and Seymour Papert set out such limits in 1969. The committee says this led to a pause in funding.
- **Source:** Scientific Background to the Nobel Prize in Physics 2024, https://www.nobelprize.org/uploads/2024/11/advanced-physicsprize2024-3.pdf, "Historical background". That section read.
- **Kind:** documented. A short retrospective by a prize committee, not a study of the funding.
- **Current?** The mathematical limit is real, and training several layers removed it (C1). Whether the book caused the funding gap is disputed (B2).
- **Find on page:** "led to a hiatus funding-wise"

#### B2. A historian who interviewed those involved says neural network research was in crisis years before the book appeared
- **Track:** status: disputed | by: Mikel Olazaran | from: expert | published: 1993 | checked: 2026-12-28 | shelf: 365d | about: history, neural-networks, funding, people | see: B1
- **What it says:** Olazaran found that Minsky and Papert's arguments were well known by the mid-1960s and were already hurting the field. It seems that Rosenblatt could not get military money for his projects in the second half of that decade; the exact date is unclear. A former Navy funding officer recalled that he had failed to attract more money well before the book. Two other leading network projects also ran into trouble in the mid-1960s. He calls the book the "final push". In his view the belief that it proved networks hopeless was a result of the quarrel, not its cause.
- **Source:** A Sociological History of the Neural Network Controversy (Advances in Computers 37), https://gwern.net/doc/ai/nn/1993-olazaran.pdf, the sections on Perceptrons and on funding. Read in part.
- **Kind:** opinion. A historian's case built on interviews decades later. He says information on the funding was not easy to get.
- **Current?** The most detailed account found. The simpler story (B1) is still the one usually told.
- **Find on page:** "well known by the mid-"

#### B3. Britain's 1973 Lighthill report said AI had not delivered, because possibilities multiply faster than programs can search
- **Track:** status: history | by: University of Cambridge (James Lighthill), for the Science Research Council | from: expert | published: 1972-07 | checked: 2026-12-28 | shelf: never | about: history, uk, funding
- **What it says:** Lighthill, a mathematician from outside the field, wrote that no part of it had yet had the major impact promised. He was hardest on work meant to join industrial automation to the study of the brain, including robots. His main explanation was "combinatorial explosion": the number of cases to consider grows explosively as a program's knowledge grows. Thomas Haigh says the report was commissioned to justify ending support for one Edinburgh lab.
- **Source:** Artificial Intelligence: A General Survey, https://www.chilton-computing.org.uk/inf/literature/reports/lighthill_report/p001.htm, sections 2 and 3, read in part; There Was No 'First AI Winter', https://zoo.cs.yale.edu/classes/cs200/lectures/AIACMDec2023.pdf.
- **Kind:** opinion. Lighthill calls it his personal view. It is dated July 1972 and usually cited as the 1973 report.
- **Current?** A record. How far it affected funding outside Britain is unclear (B5).
- **Find on page:** "major impact that was then promised"; "with the specific intent of justifying"

#### B4. The usual dating gives two AI winters, about 1974 to 1980 and 1987 to 2000
- **Track:** status: disputed | by: Wikipedia editors | from: outside | published: live | checked: 2026-12-28 | shelf: 365d | about: history, funding | see: B5
- **What it says:** An "AI winter" is a period when money and interest fall sharply. In the usual account the first followed the Lighthill report and tighter US military funding, and the second followed the 1987 collapse of the market for specialist AI computers and the troubles of expert systems. The same article now also says that the 1974 cuts touched only the biggest labs and did not slow progress.
- **Source:** AI winter, https://en.wikipedia.org/wiki/AI_winter, opening and the 1974 and 1980s sections. Read in part.
- **Kind:** reported. An encyclopedia page; the dates are a convention.
- **Current?** The late-1980s slump is accepted. The 1970s one is disputed (B5).
- **Find on page:** "lasted approximately from 1974–1980 and 1987–2000"

#### B5. A historian argues there was no AI winter in the 1970s: membership of one AI group nearly tripled
- **Track:** status: disputed | by: University of Wisconsin-Milwaukee (Thomas Haigh) | from: expert | published: 2023-12 | checked: 2026-12-28 | shelf: 365d | about: history, funding | see: B4
- **What it says:** Membership of the US computing society's AI group rose from 1,241 in 1973 to 3,500 by mid-1978, faster than the society as a whole. Use of the phrase "artificial intelligence" in books grew too. Haigh allows that a few elite labs with military money may have suffered. People from those labs wrote the memoirs, he says, so their bad years became the field's.
- **Source:** There Was No 'First AI Winter' (Communications of the ACM), https://zoo.cs.yale.edu/classes/cs200/lectures/AIACMDec2023.pdf. A Yale course's copy, since the publisher's site refused; read in full.
- **Kind:** opinion. Two rough stand-ins for the field's health, neither of them money. He calls it a first step.
- **Current?** No detailed reply was found.
- **Find on page:** "membership had almost tripled, to 3,500"

#### B6. In the 1980s companies and governments poured money into expert systems, programs built from specialists' rules
- **Track:** status: history | by: University of Wisconsin-Milwaukee (Thomas Haigh) | from: expert | published: 2024-02 | checked: 2026-12-28 | shelf: never | about: history, business, funding, government
- **What it says:** The showpiece was XCON, which worked out how to assemble customers' computer orders for Digital Equipment. The company boasted that it and a related system saved over $40 million a year. Edward Feigenbaum used Japan's Fifth Generation project (begun in 1981) to argue for public money in the US, and in 1983 the Pentagon's research agency began a large programme. Another project, Cyc, set out to write down everyday knowledge by hand. It now holds 30 million rules and never reached its original aim.
- **Source:** How the AI Boom Went Bust (Communications of the ACM), https://zoo.cs.yale.edu/classes/cs200/lectures/AIACMFeb2024.pdf. A Yale course's copy; read in full.
- **Kind:** opinion. A historian's account; the savings are the company's own claim. Wikipedia's AI winter page gives $40 million over six years, and its XCON page tens of millions a year. The 1981 date is also from the AI winter page.
- **Current?** A record; the boom ended within the decade (B7).
- **Find on page:** "saved more than $40 million a year"

#### B7. The expert-system bubble burst in the late 1980s, partly because rules needed experts to maintain them
- **Track:** status: history | by: University of Wisconsin-Milwaukee (Thomas Haigh) | from: expert | published: 2024-02 | checked: 2026-12-28 | shelf: never | about: history, business, funding
- **What it says:** At a 1984 meeting Drew McDermott sketched a worst case some called the "AI winter": failed projects, dead startups and no money. Haigh says that is what happened by the end of the decade. By 1989 Digital had 59 technical staff maintaining its expert systems, more than most firms could afford. The Pentagon dropped its robot vehicle at the end of 1987. Mentions of AI in books kept falling until at least 2010, and by Haigh's count no Turing Award from 1995 to 2010 went to AI. Outside the US and Britain the picture differed: in South Korea AI papers and funding rose into the early 1990s.
- **Source:** How the AI Boom Went Bust, https://zoo.cs.yale.edu/classes/cs200/lectures/AIACMFeb2024.pdf, "The AI Winter". Read in full.
- **Kind:** opinion. A historian's account. His "two-decade slump" is about talk and prestige; learning methods advanced meanwhile under other names (C2, C3).
- **Current?** A record, and not seriously disputed for the US and Britain.
- **Find on page:** "real AI winter: a two-decade slump"; "59 technical staff members"

### C. Learning machines advance quietly, 1970 to 2011

#### C1. Backpropagation was published in 1970 and made famous in 1986
- **Track:** status: history | by: IDSIA (Jürgen Schmidhuber); Royal Swedish Academy of Sciences | from: expert | published: 2014 | checked: 2026-12-28 | shelf: never | about: history, neural-networks, machine-learning, people
- **What it says:** Backpropagation works out how much each weight in a network added to an error, so that every layer can be adjusted. Seppo Linnainmaa's 1970 Finnish master's thesis gave the efficient form, without mentioning neural networks. Paul Werbos applied it to them by 1982. In 1986 David Rumelhart, Geoffrey Hinton and Ronald Williams showed that it lets inner layers discover useful features on their own. The Nobel committee also says the 1986 team reinvented an existing scheme, and that their advance was showing what inner layers could do.
- **Source:** Who Invented Backpropagation?, https://people.idsia.ch/~juergen/who-invented-backpropagation.html, main text read; Scientific Background to the Nobel Prize in Physics 2024, https://www.nobelprize.org/uploads/2024/11/advanced-physicsprize2024-3.pdf, "The 1980s". The original papers were not opened.
- **Kind:** documented. Schmidhuber is a party to credit disputes (F1), but the prize committee agrees on this point.
- **Current?** Still how networks are trained: `Machine learning and neural networks - the basics.md`, A4.
- **Find on page:** "Finnish master student Seppo Linnainmaa"; "reinvented a scheme for this"

#### C2. From 1972 an IBM team used statistics in place of grammar rules, was told this was not science, and won
- **Track:** status: history | by: Johns Hopkins University (Frederick Jelinek; Kenneth Church) | from: expert | published: 2009 | checked: 2026-12-28 | shelf: never | about: history, speech, machine-learning, data, people
- **What it says:** Jelinek's group treated speech recognition, and later translation, as working out the likeliest words from large collections of examples. In March 1988 an anonymous reviewer for the Coling conference wrote that its translation work was out of scope, since the crude force of computers is not science. Jelinek calls this a rejection, but a paper by the team did appear at that year's conference. By 2009 Jelinek could call the approach clearly dominant. Church, who took part, cites a study that dates the wider shift in language research to 1988. He also guessed that the pendulum might swing back to rules in the 2010s. It went further towards learning instead (D2, D4).
- **Source:** The Dawn of Statistical ASR and MT (Computational Linguistics 35(4)), https://aclanthology.org/www.mt-archive.info/CL-2009-Jelinek.pdf; A Pendulum Swung Too Far, https://languagelog.ldc.upenn.edu/myl/ldc/swung-too-far.pdf. Read in part. The published paper: A Statistical Approach to Language Translation, https://aclanthology.org/C88-1016/ (listing only).
- **Kind:** opinion. Winners telling their own story, though Church worries they won too completely.
- **Current?** A record. The comment on Church's guess is the editor's.
- **Find on page:** "The statistical approach is clearly dominant"; "A Return to Rationalism?"

#### C3. LSTM (1997) let networks that read step by step remember across more than 1,000 steps
- **Track:** status: history | by: TU Munich and IDSIA (Sepp Hochreiter, Jürgen Schmidhuber) | from: expert | published: 1997 | checked: 2026-12-28 | shelf: never | about: history, neural-networks, architectures, people
- **What it says:** In earlier networks of this kind the training signal faded or blew up as it travelled back through time, so distant links were hardly learned. Long Short-Term Memory adds cells that hold information, with gates that learn when to let it in and out. The 1,000-step result comes from artificial test problems, not real language or speech.
- **Source:** Long Short-Term Memory (Neural Computation 9(8)), https://www.bioinf.jku.at/publications/older/2604.pdf, abstract and introduction. Read in part.
- **Kind:** measured. The authors' own tests, on artificial tasks.
- **Current?** The Transformer has since replaced such networks in the main language models (D4).
- **Find on page:** "minimal time lags in excess of 1000"

#### C4. Deep Blue beat the world chess champion in 1997 by searching 200 million positions a second, not by learning
- **Track:** status: history | by: IBM | from: outside | published: undated | checked: 2026-12-28 | shelf: never | about: history, compute, search
- **What it says:** Garry Kasparov beat the machine 4-2 in 1996. In the May 1997 rematch it won 3.5-2.5, the first match win over a reigning champion at normal tournament speed. IBM credits brute computing power, plus rules for judging positions that were improved with hired grandmasters.
- **Source:** Deep Blue, https://www.ibm.com/history/deep-blue. Read in full.
- **Kind:** documented. The maker's own history page.
- **Current?** A record. Twenty years later AlphaZero learned chess by itself and beat a leading program while looking at far fewer positions: `Machine learning and neural networks - the basics.md`, F2.
- **Find on page:** "200 million chess positions per second"

#### C5. Driverless vehicles went from 7 miles to finishing a 132-mile desert course in 19 months
- **Track:** status: history | by: Wikipedia editors, on contests run by DARPA | from: outside | published: live | checked: 2026-12-28 | shelf: never | about: history, self-driving, robots
- **What it says:** In the Pentagon research agency's first race, in March 2004, the best vehicle managed 7.32 miles and nobody won. In October 2005 five vehicles finished a 132-mile course, led by Stanford's Stanley. A 2007 contest added traffic and road rules.
- **Source:** DARPA Grand Challenge, https://en.wikipedia.org/wiki/DARPA_Grand_Challenge, sections on 2004, 2005 and 2007. Read in part; the agency's own page would not load.
- **Kind:** reported. An encyclopedia page on well-recorded public events.
- **Current?** A record. An empty desert was the easy part: ordinary driving services took many more years.
- **Find on page:** "Five vehicles successfully completed the 212 km (132 mi) course"

#### C6. Watson won a quiz show in 2011, then mostly failed to become the doctor IBM promised
- **Track:** status: history | by: IEEE Spectrum (Eliza Strickland); IBM | from: outside | published: 2019-04-02 | checked: 2026-12-28 | shelf: never | about: history, medicine, business
- **What it says:** IBM's question-answering computer beat the two best *Jeopardy!* champions on television in February 2011. The next day IBM announced a move into medicine, with products promised in 18 to 24 months. Eight years later the magazine found that the first projects had produced no products and that many later ones had fizzled. One cancer centre dropped its Watson project after spending $62 million.
- **Source:** How IBM Watson Overpromised and Underdelivered on AI Health Care, https://spectrum.ieee.org/how-ibm-watson-overpromised-and-underdelivered-on-ai-health-care, opening sections; Watson, Jeopardy! champion, https://www.ibm.com/history/watson-jeopardy.
- **Kind:** reported. An engineering magazine's investigation, set beside IBM's own page.
- **Current?** A record of the gap between a contest and a messy job.
- **Find on page:** "did not yield commercial products"; "Brad Rutter and Ken Jennings"

### D. Deep learning takes over, 2009 to 2020

#### D1. ImageNet (2009) bet that better vision needed far more labelled pictures, sorted by paid internet workers
- **Track:** status: history | by: Princeton University (Jia Deng, Li Fei-Fei and others) | from: expert | published: 2009 | checked: 2026-12-28 | shelf: never | about: history, vision, data, benchmarks, people
- **What it says:** The first version had 3.2 million checked images in 5,247 categories, taken from the web and labelled through Amazon's Mechanical Turk, a marketplace for small paid tasks. The aim was tens of millions. A yearly contest built on it became the field's main test.
- **Source:** ImageNet: A Large-Scale Hierarchical Image Database, https://papers.baulab.info/papers/also/Deng-2009.pdf. A copy on a research lab's site; abstract, introduction and collection section read.
- **Kind:** documented. The builders describing their own data.
- **Current?** A record. The labels have errors, and scores on it need care: `Machine learning and neural networks - the basics.md`, D3.
- **Find on page:** "5247 synsets and 3.2 million images"

#### D2. AlexNet's 2012 win, 15.3% error against 26.2%, showed that big data, graphics chips and old ideas worked together
- **Track:** status: history | by: University of Toronto (Alex Krizhevsky, Ilya Sutskever, Geoffrey Hinton) | from: expert | published: 2012 | checked: 2026-12-28 | shelf: never | about: history, neural-networks, vision, compute, people
- **What it says:** The contest had 1,000 kinds of object and allowed five guesses. The winner was a neural network with 60 million adjustable numbers, trained for five to six days on two graphics cards made for games. The runner-up used features designed by hand. The 15.3% came from averaging seven networks, two of them first trained on extra ImageNet pictures. Five networks without that extra data scored 16.4%.
- **Source:** ImageNet Classification with Deep Convolutional Neural Networks, https://proceedings.neurips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf, introduction, training and results. Read in part.
- **Kind:** measured. The authors' entry, scored on the contest's hidden test pictures.
- **Current?** The design is long overtaken. What came next in vision is in `Machine learning and neural networks - the basics.md`, B3.
- **Find on page:** "compared to 26.2% achieved by the second-best entry"

#### D3. Computing used to train notable models doubled about every 20 months before 2010, then about every 6
- **Track:** status: history | by: Jaime Sevilla and others (Epoch AI) | from: expert | published: 2022-02-11 | checked: 2026-12-28 | shelf: never | about: history, compute, scaling
- **What it says:** Before 2010 growth kept pace with cheaper chips (a range of 16 to 31 months). From 2010 to 2022 it was far faster (5 to 7 months). From late 2015 a separate group of giant company models appeared, using 10 to 100 times more than others.
- **Source:** Compute Trends Across Three Eras of Machine Learning, https://arxiv.org/pdf/2202.05924, abstract and results tables. Read in part.
- **Kind:** measured. Estimates pieced together from papers. Only 19 systems cover the years to 2009.
- **Current?** A record to 2022. For the pace since 2020 see `Pretraining, data and scaling laws.md`, F1.
- **Find on page:** "roughly every 20 months"

#### D4. Attention (2014) and the Transformer (2017) came from machine translation and now underlie the main language models
- **Track:** status: history | by: Université de Montréal (Dzmitry Bahdanau, Kyunghyun Cho, Yoshua Bengio); Google (Ashish Vaswani, Noam Shazeer and others) | from: expert | published: 2017-06-12 | checked: 2026-12-28 | shelf: never | about: history, transformers, architectures, people
- **What it says:** Early neural translators squeezed a whole sentence into one fixed list of numbers and did badly on long ones. Bahdanau's team let the model look back at the relevant source words for each word it wrote, though it still trailed an established phrase-based system on ordinary text. In 2017 the Google team kept only this looking-back, called attention, and dropped reading word by word. All words could then be processed at once. Its big model set records in translation after 3.5 days on eight chips.
- **Source:** Attention Is All You Need, https://arxiv.org/html/1706.03762v7; Neural Machine Translation by Jointly Learning to Align and Translate, https://arxiv.org/pdf/1409.0473. Read in part.
- **Kind:** measured. Each team testing its own system.
- **Current?** Still the base design, with changes: `Transformers, tokens and context windows.md`, A1 and D5.
- **Find on page:** "based solely on attention mechanisms"; "from having to squash all the"

#### D5. Picture-making AI came by two routes: rival networks (2014) and removing noise step by step (2015 to 2020)
- **Track:** status: history | by: Université de Montréal (Ian Goodfellow and others); Stanford (Jascha Sohl-Dickstein and others); UC Berkeley (Jonathan Ho and others); Stability AI | from: expert | published: 2014-06-10 | checked: 2026-12-28 | shelf: never | about: history, images, diffusion
- **What it says:** Generative adversarial networks (GANs) set one network to make fakes and another to spot them. Diffusion models learn to undo the gradual destruction of an image by noise. The idea was published in 2015, and a 2020 paper showed that it could make high-quality pictures. In 2022 the public got tools that draw from a written description, including DALL-E 2 and the freely downloadable Stable Diffusion (22 August).
- **Source:** Generative Adversarial Networks, https://arxiv.org/abs/1406.2661; Deep Unsupervised Learning using Nonequilibrium Thermodynamics, https://arxiv.org/abs/1503.03585; Denoising Diffusion Probabilistic Models, https://arxiv.org/abs/2006.11239 (abstracts); Stable Diffusion Public Release, https://stability.ai/news/stable-diffusion-public-release; DALL·E 2, https://openai.com/index/dall-e-2/.
- **Kind:** documented. The inventors' papers and the makers' announcements.
- **Current?** A record. Today's tools belong in `Image and video generation.md`.
- **Find on page:** "destroy structure in a data distribution"; "high quality image synthesis results"; "public release of stable diffusion"

#### D6. AlphaGo beat a Go legend 4-1 in 2016 by joining neural networks to search and practice against itself
- **Track:** status: history | by: Google DeepMind | from: expert | published: undated | checked: 2026-12-28 | shelf: never | about: history, rl, google
- **What it says:** Go has far too many positions to search as Deep Blue searched chess. One network suggested moves and another judged who was winning, and both guided a search. The system learned from thousands of expert games, then improved by playing versions of itself. It beat Lee Sedol, winner of 18 world titles, in Seoul in March 2016.
- **Source:** AlphaGo, https://deepmind.google/research/alphago/. Read in full.
- **Kind:** documented. The maker's own page, including its claim to be a decade ahead of expectations.
- **Current?** A record. Later superhuman Go programs lose to odd tricks: `Machine learning and neural networks - the basics.md`, F3.
- **Find on page:** "4-1 victory in Seoul"

#### D7. The top prizes came late: Turing Awards for deep learning (2018) and reinforcement learning (2024), and two Nobels (2024)
- **Track:** status: history | by: Association for Computing Machinery; US National Science Foundation | from: outside | published: 2019-03-27 | checked: 2026-12-28 | shelf: never | about: history, people, neural-networks, rl
- **What it says:** Yoshua Bengio, Geoffrey Hinton and Yann LeCun shared the 2018 Turing Award, announced in March 2019. The citation says that in the early 2000s they were among a small group still committed to neural networks. Andrew Barto and Richard Sutton won the 2024 award, announced on 5 March 2025, for reinforcement learning, or learning by trial and reward. The 2024 physics Nobel went to John Hopfield and Hinton. Half the chemistry prize went to Demis Hassabis and John Jumper for AlphaFold.
- **Source:** Fathers of deep learning revolution receive the ACM A.M. Turing Award, https://www.eurekalert.org/news-releases/508417; NSF news, https://www.nsf.gov/news/ai-pioneers-andrew-barto-richard-sutton-win-2025-turing. Read in part. The Nobels: `Machine learning and neural networks - the basics.md`, B1.
- **Kind:** documented. The prize-giver's release and a funder of Barto's work.
- **Current?** A record. The first of these is disputed by Schmidhuber (F1).
- **Find on page:** "were among a small group who remained committed"; "conceptual and algorithmic foundations of reinforcement learning"

### E. Language models reach the public, 2018 to 2025

#### E1. From GPT-1 to GPT-3 (2018 to 2020), one recipe was made at least ten times bigger at each step, and new skills appeared
- **Track:** status: history | by: OpenAI (Alec Radford, Tom Brown and others) | from: expert | published: 2020-05-28 | checked: 2026-12-28 | shelf: never | about: history, openai, gpt-3, pretraining, scaling
- **What it says:** GPT-1 (June 2018) joined the Transformer to an older idea: first learn from a great deal of unlabelled text. GPT-2 (February 2019) had 1.5 billion parameters, more than ten times as many, and only predicted the next word of web text. OpenAI at first held back the full model for fear of misuse. GPT-3 (May 2020) had 175 billion parameters and could pick up many tasks from a few examples in the prompt, without retraining. The paper also lists tasks where it still struggled.
- **Source:** Language Models are Few-Shot Learners, https://arxiv.org/abs/2005.14165, abstract; Better language models and their implications, https://openai.com/index/better-language-models/; Improving language understanding with unsupervised learning, https://openai.com/index/language-unsupervised/. Read in part.
- **Kind:** measured. OpenAI testing its own models.
- **Current?** A record. The formula that justified going bigger is in `Pretraining, data and scaling laws.md`, B1 and B2; more on GPT-3 in `OpenAI.md`, B1.
- **Find on page:** "10x more than any previous non-sparse language model"; "we are not releasing the trained model"

#### E2. ChatGPT (30 November 2022) was a free chat version of an existing model, and reached an estimated 100 million users in two months
- **Track:** status: history | by: OpenAI; The Register, citing UBS | from: outside | published: 2022-11-30 | checked: 2026-12-28 | shelf: never | about: history, openai, adoption, post-training
- **What it says:** OpenAI called it a research preview. It was built on a GPT-3.5 model finished early that year and trained with human feedback, much like the earlier InstructGPT. The launch post already warned that it writes convincing but wrong answers. The bank UBS estimated 100 million monthly users in January 2023, the fastest growth of any consumer app it knew of.
- **Source:** Introducing ChatGPT, https://openai.com/index/chatgpt/; ChatGPT is the fastest-growing web app in history, https://www.theregister.com/2023/02/03/chatgpt_most_popular_apps/. Both read in part.
- **Kind:** documented for the launch. The user count is a bank's estimate from web-traffic data, not a figure from OpenAI.
- **Current?** A record. Current numbers are in `OpenAI.md`, E1.
- **Find on page:** "plausible-sounding but incorrect or nonsensical answers"; "100 million monthly active users by January"

#### E3. In spring 2023, right after GPT-4, leading researchers warned publicly about their own field
- **Track:** status: history | by: Future of Life Institute; Center for AI Safety; MIT Technology Review (Will Douglas Heaven) | from: outside | published: 2023-03-22 | checked: 2026-12-28 | shelf: never | about: history, existential-risk, people, gpt-4
- **What it says:** OpenAI reported that GPT-4 scored around the top 10% on a simulated bar exam. An open letter of 22 March asked all labs to stop training stronger systems for at least six months. Geoffrey Hinton, then 75, left Google that spring, partly because of his age and partly to speak freely about the dangers. A one-sentence statement put the risk of extinction from AI beside pandemics and nuclear war; its signers included Hinton, Bengio, Hassabis, Altman and Amodei. LeCun agreed that machines will outsmart people but not that they would dominate or destroy them.
- **Source:** Pause Giant AI Experiments, https://futureoflife.org/open-letter/pause-giant-ai-experiments/; Geoffrey Hinton tells us why he's now scared, https://www.technologyreview.com/2023/05/02/1072528/geoffrey-hinton-google-why-scared-ai/; Statement on AI Extinction Risk, https://aistatement.com/; GPT-4 Technical Report, https://arxiv.org/abs/2303.08774 (abstract).
- **Kind:** documented. The letters themselves and an interview. The bar score is OpenAI's own test.
- **Current?** A record. No six-month pause by all labs was found. Later calls to slow down are in `AI improving AI and pacing the frontier.md`, E1.
- **Find on page:** "immediately pause for at least 6 months"; "Mitigating the risk of extinction from AI"; "he is quitting Google"

#### E4. Governments moved next: 28 countries and the EU signed a safety declaration in 2023, and the EU's AI law took force in 2024
- **Track:** status: history | by: UK government; European Commission | from: outside | published: 2023-11-01 | checked: 2026-12-28 | shelf: never | about: history, governance, regulation, eu, uk, china
- **What it says:** At Bletchley Park on 1 and 2 November 2023 the US, China and others agreed that the most capable general models could cause serious, even catastrophic, harm and that they would work together on it. It set no binding rules. The EU's AI Act, first proposed in April 2021, entered into force on 1 August 2024. It sorts uses of AI by risk and bans a few.
- **Source:** The Bletchley Declaration, https://www.gov.uk/government/publications/ai-safety-summit-2023-the-bletchley-declaration/the-bletchley-declaration-by-countries-attending-the-ai-safety-summit-1-2-november-2023; AI Act enters into force, https://commission.europa.eu/news-and-media/news/ai-act-enters-force-2024-08-01_en. Both read in full.
- **Kind:** documented. The governments' own texts. The count of 28 is the editor's, from the list of signers.
- **Current?** A record. Most of the EU law applied later, and parts were delayed again: `AI in 2026 month by month.md`, D5.
- **Find on page:** "serious, even catastrophic, harm"; "enters into force"

#### E5. In one week of January 2025 OpenAI and partners announced $500 billion of data centres, and a Chinese model shook the markets
- **Track:** status: history | by: OpenAI; TechCrunch; DeepSeek | from: outside | published: 2025-01-27 | checked: 2026-12-28 | shelf: never | about: history, deepseek, openai, nvidia, investment, chinese-labs
- **What it says:** Chinese lab DeepSeek released R1 on 20 January, an open reasoning model it said matched OpenAI's o1. On 21 January OpenAI and partners announced Stargate, which said it intended to invest $500 billion over four years, $100 billion of it at once. On 27 January Nvidia's shares fell 16.9%, wiping out nearly $600 billion of value, on the idea that strong AI might not need so many expensive chips. The shares recovered, and ended the year well above their level before R1 (E7's first source).
- **Source:** Nvidia drops $600B off its market cap, https://techcrunch.com/2025/01/27/nvidia-drops-600bn-off-its-market-cap-amid-the-rise-of-deepseek; Announcing The Stargate Project, https://openai.com/index/announcing-the-stargate-project/; DeepSeek-R1 Release, https://api-docs.deepseek.com/news/news250120. Read in full.
- **Kind:** reported. The link between the model and the share fall is the press's reading. The two announcements are company claims.
- **Current?** A record. What R1 really cost is in `Chinese AI labs.md`, B1 and B2.
- **Find on page:** "stock plummet 16.9%"; "intends to invest $500 billion over the next four years"; "Performance on par with OpenAI-o1"

#### E6. Karpathy's account of 2025: the main new ingredient was training on answers a computer can check, with thinking time as a dial
- **Track:** status: history | by: Andrej Karpathy | from: expert | published: 2025-12-19 | checked: 2026-12-28 | shelf: never | about: history, rl, reasoning, post-training, gpt-5
- **What it says:** Karpathy says the standard recipe gained a long new stage: reinforcement learning on problems, such as maths and code, whose answers can be verified. OpenAI's o1 had shown it first in late 2024. In his view most of 2025's progress came from longer runs of it, on models of about the same size. It also let a model do better by thinking longer. He says ability became "jagged", very strong near checkable tasks and oddly weak elsewhere, and that he lost trust in benchmarks. GPT-5 (7 August) chose for itself when to answer fast and when to think.
- **Source:** 2025 LLM Year in Review, https://karpathy.bearblog.dev/year-in-review-2025/, read in large part; Introducing GPT-5, https://openai.com/index/introducing-gpt-5/, opening.
- **Kind:** opinion. A respected researcher's summary, written before he joined Anthropic in May 2026.
- **Current?** A record of 2025. How it works and what it costs is in `Reasoning models and thinking time.md`, B1 to B9.
- **Find on page:** "Reinforcement Learning from Verifiable Rewards"; "real‑time router that quickly decides"

#### E7. Coding agents became useful in 2025; Claude Code grew from research begun in 2021 and a prototype of late 2024
- **Track:** status: history | by: Simon Willison; Anthropic (oral history: Ben Mann, Boris Cherny, Sid Bidasaria) | from: expert | published: 2025-12-31 | checked: 2026-12-28 | shelf: never | about: history, claude-code, coding-agents, agents, anthropic-company
- **What it says:** Willison, an independent developer, had predicted that agents would not work in 2025. He says he was half right: no all-purpose assistant appeared, but agents for coding and search did. He calls February's quiet release of Claude Code the year's most important event. Anthropic staff recall coding research from 2021, a coding assistant with about 100 outside users in 2022, and an internal tool called clide. Cherny joined its Labs team in September 2024 and built a prototype. After a go-ahead around December, a larger group finished it in a two-week sprint.
- **Source:** 2025: The year in LLMs, https://simonwillison.net/2025/Dec/31/the-year-in-llms/, agent sections; The Making of Claude Code, https://www.anthropic.com/features/making-of-claude-code (July 2026), read from the page's own code because the normal text view shows only its title; a summary of it, https://tribune.net.ph/2026/07/14/inside-the-making-of-claude-code.
- **Kind:** opinion and documented. A well-informed user's view, and a company's memories of its own success.
- **Current?** A record. Today's market is in `Coding agents and how software is made now.md`, B1 to B5.
- **Find on page:** "The most impactful event of 2025 happened in February"; "an internal command-line tool called"

#### E8. In 2025 companies built over 90% of notable frontier models, and some matched or beat people on hard tests while the best misread clocks
- **Track:** status: history | by: Stanford HAI (AI Index 2026) | from: expert | published: 2026 | checked: 2026-12-28 | shelf: never | about: history, benchmarks, coding-agents
- **What it says:** Several 2025 models matched or beat human baselines on PhD-level science questions and contest maths. Scores on SWE-bench Verified, a test of fixing real software bugs, rose from 60% to near 100% in a year. Yet the top model read a clock face correctly only 50.1% of the time, and on OSWorld, a test of computer tasks, agents rose from 12% to about 66% success, so still failed about one in three.
- **Source:** The 2026 AI Index Report, https://hai.stanford.edu/ai-index/2026-ai-index-report, "Top Takeaways". The full report was not read.
- **Kind:** measured. A yearly university collection of other people's measurements.
- **Current?** A record, with a warning: OpenAI later found that at least 16% of SWE-bench Verified tasks were faulty and that models had seen some answers, so the jump overstates the gain (`Benchmarks and leaderboards.md`, C1).
- **Find on page:** "from 60% to near 100% in a single year"; "reads analog clocks correctly just 50.1%"

#### E9. Seen another way, 2025 was the year AI came down to earth
- **Track:** status: history | by: Ars Technica (Benj Edwards) | from: outside | published: 2025-12-31 | checked: 2026-12-28 | shelf: never | about: history, investment, agi-timelines
- **What it says:** Edwards describes a settling-in after the hype of 2023 and 2024: useful but unreliable tools, promised dates for human-level AI slipping, and some banks warning of a bubble while Nvidia passed $5 trillion in value. AI had nonetheless spread fast. Stanford's index puts use of generative AI at 53% of the population within three years, faster than the PC or the internet, but 28.3% in the US.
- **Source:** From prophet to product, https://arstechnica.com/ai/2025/12/from-prophet-to-product-how-ai-came-back-down-to-earth-in-2025/, opening sections; The 2026 AI Index Report, https://hai.stanford.edu/ai-index/2026-ai-index-report, "Top Takeaways".
- **Kind:** opinion, from a technology reporter. The adoption figures are measured, but the summary page does not say how "adoption" was defined.
- **Current?** A record of the mood at the end of 2025. The mood in 2026 changed again: `AI in 2026 month by month.md`.
- **Find on page:** "this year felt more like a settling-in period"; "53% population adoption within three years"

#### E10. In a 2025 study a model passed a standard three-way Turing test, but only when told to play a human character
- **Track:** status: history | by: UC San Diego (Cameron Jones, Benjamin Bergen) | from: expert | published: 2025-03-31 | checked: 2026-12-28 | shelf: never | about: history, evals, deception, gpt-4.5, llama-3.1
- **What it says:** Judges chatted for five minutes with a person and a machine at once. GPT-4.5, told to adopt a humanlike persona, was picked as the human 73% of the time, more often than the real people were. Llama 3.1 with the same prompt got 56%, about level with people. ELIZA got 23%. Without the persona, GPT-4.5 fell to 36%. Bergen says the test now measures humanlikeness more than intelligence.
- **Source:** Large Language Models Pass the Turing Test, https://arxiv.org/abs/2503.23674, abstract; UC San Diego's release, https://today.ucsd.edu/story/ai-can-seem-more-human-than-real-humans-in-a-classic-turing-test-study-finds (19 May 2026), read in full.
- **Kind:** measured. Two randomised studies planned in advance, with nearly 500 people in all. The version published in the journal PNAS was not opened.
- **Current?** A dated result on 2025 models. The authors call it the first evidence of a pass in this three-way form.
- **Find on page:** "judged to be the human 73% of the time"; "fell to a 36% win rate"

### F. Arguments about what the history means

#### F1. Schmidhuber says the three 2018 Turing Award winners took credit for others' methods
- **Track:** status: disputed | by: IDSIA (Jürgen Schmidhuber) | from: expert | published: 2023-12-14 | checked: 2026-12-28 | shelf: 365d | about: history, people, neural-networks | see: D7, F2
- **What it says:** His report, revised on 31 May 2026, says Bengio, Hinton and LeCun often republished ideas from his lab or from earlier researchers without credit, and invented none of the key algorithms. The 2026 version adds a quarrel with LeCun over a family of methods called JEPA.
- **Source:** How 3 Turing Awardees Republished Key Methods, https://people.idsia.ch/~juergen/ai-priority-disputes.html. Opening, abstract, disclaimer and JEPA section read.
- **Kind:** opinion. He states his own conflict of interest: much of the earlier work is his lab's.
- **Current?** Open. No ruling by a neutral body was found, and no 2026 reply from Hinton or Bengio.
- **Find on page:** "did not invent any of the key algorithms"

#### F2. LeCun answered in April 2026 that neither he nor Schmidhuber invented world models
- **Track:** status: disputed | by: EdTech Innovation Hub, quoting Yann LeCun (AMI Labs, NYU) | from: outside | published: 2026-04-20 | checked: 2026-12-28 | shelf: 365d | about: history, people, world-models | see: F1
- **What it says:** A world model is a system's internal way of predicting what will happen next. LeCun traces the idea to engineers of the late 1950s and early 1960s, and its use to train a controller with neural networks to a 1990 paper by Nguyen and Widrow. He says a well-known 2018 paper by Ha and Schmidhuber added only the name.
- **Source:** Yann LeCun pushes back on LinkedIn over who invented world models, https://www.edtechinnovationhub.com/news/6dsnebjgpjgww53zs5fyghm4mhxayb. Quoted passages read.
- **Kind:** reported. Second-hand from a trade site; his post was not opened. He is a party to the dispute.
- **Current?** Schmidhuber rejects this in his May 2026 revision (F1), citing his own work from 1990.
- **Find on page:** "and neither did Jürgen"

#### F3. Sutskever divides the period into research (2012 to 2020), scaling (2020 to 2025), then research again
- **Track:** status: disputed | by: Safe Superintelligence (Ilya Sutskever) | from: expert | published: 2025-11-25 | checked: 2026-12-28 | shelf: 365d | about: history, scaling, pretraining | see: F4
- **What it says:** Sutskever helped build AlexNet and co-founded OpenAI. He says that once "scaling" became the watchword everyone did the same thing. He doubts that 100 times more would transform everything, so new ideas are needed again, now with big computers. He gives the dates loosely.
- **Source:** We're moving from the age of scaling to the age of research, https://www.dwarkesh.com/p/ilya-sutskever-2, "What are we scaling?". That section read.
- **Kind:** opinion. His company is a bet on new research.
- **Current?** A handy division, not a settled one. The argument about data running out is in `Pretraining, data and scaling laws.md`, H4 to H6.
- **Find on page:** "from 2012 to 2020, it was the age of research"

#### F4. Amodei sees one smooth rise in ability beneath swings between "hitting a wall" and breakthrough
- **Track:** status: disputed | by: Anthropic (Dario Amodei) | from: anthropic-person | published: 2026-01 | checked: 2026-12-28 | shelf: 365d | about: history, scaling, forecasts | see: F3, F5
- **What it says:** Amodei says public opinion changes every few months while measured ability has climbed steadily. Three years earlier models struggled with school arithmetic; by early 2026 some strong engineers handed them almost all their coding. If the trend continues, he says, AI beats people at nearly everything within a few years at most. He says that this is not certain.
- **Source:** The Adolescence of Technology, https://darioamodei.com/essay/the-adolescence-of-technology, introduction. That part read.
- **Kind:** opinion. The head of a company that sells the technology. The passage gives examples, not a chart.
- **Current?** Compare F3 and F5. Whether progress sped up in 2026 is in `AI in 2026 month by month.md`, H5.
- **Find on page:** "there has been a smooth, unyielding increase"

#### F5. Brooks, after fifty years in the field, calls this the craziest of its hype cycles
- **Track:** status: disputed | by: Rodney Brooks (Robust.AI, MIT emeritus) | from: expert | published: 2026-01-01 | checked: 2026-12-28 | shelf: 365d | about: history, investment, forecasts, robots | see: F4
- **What it says:** Brooks began graduate work on machine learning in January 1976. He says every cycle assumed that one favoured technology would deliver every ability people want. This time there are two: large language models and humanoid robots. The excitement does not show that the money will be earned back within ten years, he says.
- **Source:** Predictions Scorecard, 2026 January 01, https://rodneybrooks.com/predictions-scorecard-2026-january-01/. The passages on hype read.
- **Kind:** opinion. He co-founded a robotics company, and he admits he did not foresee language models (`Experts elsewhere.md`, B9).
- **Current?** His view at the start of 2026.
- **Find on page:** "but this time around is the craziest"

#### F6. Marcus says coding agents prove that rule-based AI is back; the evidence he gives is thin
- **Track:** status: disputed | by: Gary Marcus (NYU emeritus) | from: expert | published: 2026-04-11 | checked: 2026-12-28 | shelf: 365d | about: history, coding-agents, claude-code, architectures | see: E6
- **What it says:** Marcus points to a file in Claude Code's leaked program code: 3,167 lines, much of it a big set of if-then rules. He calls this the classic symbolic AI of McCarthy, Minsky and Simon, and concludes that Claude Code is better because it mixes rules with a neural network, not because of scale.
- **Source:** The biggest advance in AI since the LLM, https://garymarcus.substack.com/p/the-biggest-advance-in-ai-since-the. Read in full.
- **Kind:** opinion. He has argued for this mix for 25 years and claims vindication. One file shows how the product is built, not where its ability comes from, and he measures nothing. The line count was not checked.
- **Current?** Contested. Karpathy credits training on checkable answers for most of 2025's gains (E6). What the software around a model adds is in `Agent harnesses and long-running agents.md`.
- **Find on page:** "straight out of classical symbolic AI"

## Not covered
- **Original papers.** McCulloch and Pitts, Hebb, Rosenblatt, *Perceptrons*, the ALPAC report, Simon and Newell's 1958 paper and the 1986 backpropagation paper were read about, not read.
- **The world outside the US, Britain and Canada.** Soviet, Japanese, Chinese, Korean and most European work is thin here, as it is in most English-language histories. Haigh says so too (B7).
- **The 1990s and 2000s.** Haigh's later column on those years ("Between the Booms", November 2024) could not be opened. Support vector machines, Bayesian networks, recommender systems and early web search have no finding. Nor do early robots, or science-fiction influences.
- **Money.** No year-by-year series of AI funding was found. That is what the argument about winters most needs.
- **Bias and harm.** The history of face recognition, unfair scoring systems and AI ethics before 2023 is missing.
- **Left to other files.** Each lab's models and deals, how the methods work, chips and power, court cases, forecasts, and everything from 2026.
