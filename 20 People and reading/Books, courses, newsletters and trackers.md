# Books, courses, newsletters and trackers
What to read, watch and take on AI, by level, and which standing sites report what is new, with their feed addresses. The people behind many of these are in "Experts elsewhere" and "Experts at Anthropic". Using Claude to study is in "Learning and schoolwork", and the evidence on AI tutors is in "Education and learning".

## In short
As of 2026-12-28.

- **Practise more than you watch.** In a randomized Harvard physics experiment, students felt they learned more from a polished lecture but scored higher after working problems (A1). In one large online course, people who also did interactive exercises scored 66% on the final against 57%, though they had chosen to do the extra work (A2).
- **Most people who sign up for a free online course do not finish it.** In 2017-18 about 3% of sign-ups to Harvard and MIT online courses ended in completion, and 15% among people who had said they meant to finish. Among those who paid for a certificate it was 46%, probably in part because they were keener to begin with (A3).
- **Do the exercise yourself, and use AI as a tutor.** Stanford's build-a-model course strongly encourages students to switch AI code completion off. Neel Nanda says to use chatbots heavily for explaining and quizzing, but not to copy their code while learning. Andrew Ng says chatbots are bad for learning; the wider evidence is more mixed than that, and depends on how they are used (A4, A5, D2).
- **With no coding, start free.** Watch 3Blue1Brown's short explainer or Karpathy's general-audience videos, then take Anthropic's 3.5-hour course on why AI fails (B1, B2). For one book on how we got here, try Kevin Roose's The AGI Chronicles. Kirkus praised it highly; The New Republic liked the storytelling but not its handling of what counts as intelligence. Pair it with a sceptical book (B5, B7).
- **With Python, build something small.** Go from Karpathy or fast.ai to Raschka's two books. Stanford's CS336 is the hardest and most complete free course found, though you will probably pay for computing time (C1, C4, C6). The classic textbooks are still good for foundations but predate today's language models (C7).
- **Many old reading lists are broken.** Michael Nielsen took his neural network book offline in November 2026. Anthropic's GitHub courses were archived in September. Papers with Code closed in 2025. METR's public chart of agent task lengths was marked as no longer updated in September 2026 (C9, C10, E6, E7).
- **Yearly reports are for trends, not for who leads now.** The AI Index model rankings date from March 2026, and the International AI Safety Report covers nothing after November 2025. For current numbers, use Epoch AI's free data (E1, E3, E5).
- **Check who pays.** An Anthropic co-founder writes Import AI. Arena, the best-known voting leaderboard, is a company valued at $3.1 billion. Groups on both sides of the AI debate have paid video creators (E8, F2, F4, F5).
- **Most good sources have a working feed, listed below.** Anthropic's main news page, its alignment blog and The Batch do not appear to. Its interpretability site, platform release notes and Claude Code changelog do (F1).

## Where sources disagree
- **Are chatbots bad for learning?** Ng says yes, and that added "study modes" do not fix it. Stanford's review of the research finds mixed results that depend on use, and two 2026 trials found US college students learning better with general chatbots (A4, and `Education and learning.md`, D4). Ng is building a competing product. Year-long trials with an exam taken without AI would settle it.
- **How seriously to take the best-known extinction book.** Yudkowsky and Soares say superhuman AI built with anything like today's methods would kill everyone. Zvi Mowshowitz agrees if "probably" is added. Clara Collier, who also worries about AI, calls the book less coherent than their older work. Narayanan and Kapoor's book puts the harm in bad predictions about people today (B7, B8). The argument itself is in "The big-risk debate".
- **Who is paying whom to talk about AI.** Sabine Hossenfelder says a sponsor's offer came with sentences to read. ControlAI says it dealt only with her manager, and that its notes on the main script are not binding, though it does set some conditions (F4). The emails and contract would settle it.

## Where to start, by level
The order is this file's judgement. No study compares these courses with one another.

| If you | Start with | Then |
|---|---|---|
| have an hour or two | 3Blue1Brown's "Large Language Models explained briefly" (B1) | Karpathy's "Deep Dive into LLMs like ChatGPT" (B1) |
| use AI but don't code | AI capabilities and limitations, 3.5 hours, free (B2) | Claude 101 and AI Fluency (B3), then Co-Existence (B6) |
| want the story and the arguments | The AGI Chronicles (B5) | AI Snake Oil (B7) and If Anyone Builds It, Everyone Dies (B8), read as opposing views |
| code but are new to machine learning | Google's Machine Learning Crash Course (B4) or fast.ai (C1) | Karpathy's Zero to Hero (C1) |
| want to know how language models work inside | Raschka's Build a Large Language Model (C4) | Jurafsky and Martin (C2), then CS336 (C6) |
| want to train or tune models | Hugging Face's Training Agents course, units 0 to 4 so far (C8) | Lambert's RLHF book (C5), Raschka's reasoning book (C4) |
| build products on top of models | Claude Platform 101 and the short API courses (B3) | AI Engineering and Evals for AI Engineers (C8) |
| want to work on AI safety | BlueDot's 90-minute course (D1) | ARENA's free curriculum and Nanda's guide (D1, D2) |

## Sites and feeds
A feed is an address that a reader app or script checks for new posts. Each was fetched once on 28 December 2026. "Newest" is the date of its latest entry that day.

| Source | Good for | Feed | Newest |
|---|---|---|---|
| Claude articles | Product news and how-to from Anthropic | https://claude.com/resources/articles/rss.xml | 21 Dec |
| Claude developer blog | Building with Claude | https://claude.dev/rss.xml | 21 Dec |
| Claude Platform release notes | API and model changes | https://platform.claude.com/docs/en/release-notes/feed.xml | 22 Dec |
| Claude Code changelog | Each new version | https://code.claude.com/docs/en/changelog/rss.xml | 24 Dec |
| Transformer Circuits | Anthropic's interpretability research | https://transformer-circuits.pub/feed.xml | 18 Dec |
| OpenAI | Its own announcements | https://openai.com/news/rss.xml | 23 Dec |
| Google DeepMind | Its own announcements | https://deepmind.google/blog/rss.xml | 27 Dec |
| Hugging Face | Open models and tools | https://huggingface.co/blog/feed.xml | 21 Dec |
| METR | Independent tests of agents | https://metr.org/feed.xml | 22 Dec |
| Epoch AI | Data on compute, benchmarks and spending | https://epoch.ai/atom.xml | 23 Dec |
| AI Incident Database | Reports of harm | https://incidentdatabase.ai/rss.xml | 27 Dec |
| arXiv, language papers | New papers, not peer reviewed (E9) | https://rss.arxiv.org/rss/cs.CL | 28 Dec |
| Alignment Forum | Technical safety discussion | https://www.alignmentforum.org/feed.xml | 23 Dec |
| Simon Willison | Hands-on tests of new models | https://simonwillison.net/atom/everything/ | 27 Dec |
| Zvi Mowshowitz | Long digests of the whole debate | https://thezvi.substack.com/feed | 27 Dec |
| Interconnects (Nathan Lambert) | Training methods and open models | https://www.interconnects.ai/feed | 19 Dec |
| Ahead of AI (Sebastian Raschka) | How new models are built | https://magazine.sebastianraschka.com/feed | 21 Dec |
| Understanding AI (Timothy B. Lee) | Plain-language reporting | https://www.understandingai.org/feed | 18 Dec |
| One Useful Thing (Ethan Mollick) | AI at work and in teaching | https://www.oneusefulthing.org/feed | 21 Dec |
| Transformer | AI politics and policy | https://www.transformernews.ai/feed | 23 Dec |
| Latent Space | News for AI engineers | https://www.latent.space/feed | 26 Dec |
| SemiAnalysis | Chips and data centers | https://newsletter.semianalysis.com/feed | 23 Dec |
| ChinaTalk | China and chips | https://www.chinatalk.media/feed | 26 Dec |
| Dwarkesh Patel | Long interviews | https://www.dwarkesh.com/feed | 22 Dec |
| Gary Marcus | The sceptic's case | https://garymarcus.substack.com/feed | 27 Dec |
| Import AI (Jack Clark) | New papers, with comment (F2) | https://importai.substack.com/feed | 7 Dec |
| AI as Normal Technology | The case for slow change | https://www.normaltech.ai/feed | 23 Nov |
| Andrej Karpathy | Occasional essays | https://karpathy.bearblog.dev/feed/ | 1 Nov |
| Lilian Weng | Rare, careful surveys | https://lilianweng.github.io/index.xml | 4 Jul |

**No feed found; look at the page:** Anthropic news (https://www.anthropic.com/news), its alignment blog (https://alignment.anthropic.com/), The Batch (https://www.deeplearning.ai/the-batch/, weekly by email), Artificial Analysis (https://artificialanalysis.ai/), Arena's blog, Stanford HAI and the UK AI Security Institute.

## Findings

### A. How to learn from courses, books and videos

#### A1. A polished lecture can make students feel they learned more when they learned less than from working problems
- **Track:** status: current | by: Harvard (Louis Deslauriers, Greg Kestin and others) | from: expert | published: 2019-09-04 | checked: 2026-12-28 | shelf: 365d | about: education, reading
- **What it says:** In week 12 of an introductory physics course, half the class was assigned at random to a highly polished lecture and half to a problem-solving session with the same content. Then they swapped. Students rated the lectures higher for learning but scored higher on 12-question tests after the active sessions. The lead author says the effort of active work can be mistaken for poor learning. So how clear a video felt is a bad guide to what you took from it.
- **Source:** Study shows students in 'active learning' classrooms learn more than they think, https://news.harvard.edu/gazette/story/2019/09/study-shows-that-students-learn-more-when-taking-part-in-classrooms-that-employ-active-learning-strategies/. Read in full. The paper itself (PNAS) refused to load.
- **Kind:** measured. Randomized, but one course, two class meetings and tests straight afterwards. This is the university's own account of its researchers, and gives no effect size.
- **Current?** A finding about people, not models. Nothing read here contradicts it.
- **Find on page:** "Actual learning and feeling of learning were strongly anticorrelated"

#### A2. In one large online course, doing exercises went with about six times more learning than watching or reading
- **Track:** status: partly | by: Carnegie Mellon (Ken Koedinger and others) | from: expert | published: 2015-09-14 | checked: 2026-12-28 | shelf: 365d | about: education, reading
- **What it says:** In a psychology course, 18,645 people had lectures only and averaged 57% on the final. Another 9,075 also had interactive practice with feedback and averaged 66%. The gap remained after adjusting for background. Each exercise done went with six times the learning of each video watched or page read. A 2025 study of a high school Java course did not find this effect on learning, but its authors say their sample was probably too small. It did find that people who did more exercises kept going longer.
- **Source:** Learning Is Not a Spectator Sport, https://www.cmu.edu/news/stories/archives/2015/september/moocs-vs-oli.html. Read in full. Can Motivated Students Do More Activities?, https://par.nsf.gov/servlets/purl/10632298, abstract, results and discussion.
- **Kind:** measured. Not randomized: people chose the extra practice. Carnegie Mellon was testing its own course system.
- **Current?** The direction agrees with the randomized result in A1. The "six times" is a correlation from one course and should not be quoted as a general rule.
- **Find on page:** "six times greater than for each video watched" / "likely too small to identify the effect"

#### A3. Few people finish free online courses, and six years of data showed no improvement
- **Track:** status: partly | by: MIT (Justin Reich, José Ruipérez-Valiente) | from: expert | published: 2019-01 | checked: 2026-12-28 | shelf: 365d | about: education, reading
- **What it says:** The data cover 12.67 million sign-ups by 5.63 million people for Harvard and MIT courses on edX, to 2018. In 2017-18, 3.13% of all participants finished, down from nearly 6% in 2014-15. Among people who had said they intended to finish it was 15%. Among those who paid for a verified certificate it was 46%, against 56% the year before. About half of those who signed up (52%) never opened the course. Paying does not prove that money causes finishing, since keener people pay.
- **Source:** Study offers data to show MOOCs didn't achieve their goals, https://www.insidehighered.com/digital-learning/article/2019/01/16/study-offers-data-show-moocs-didnt-achieve-their-goals, for the yearly rates. The authors' manuscript, https://webs.um.es/jruiperez/papers/journals/2019_Science_MOOCPivot_postprint.pdf, for the sample, the 52% and the 15% (supplementary table). Both read.
- **Kind:** measured. Platform records from two universities. Many people sign up without meaning to finish.
- **Current?** The data stop in 2018. Later claims that AI tutors raise completion were seen only in small studies without a proper comparison group, so none is used here.
- **Find on page:** "3.13 percent completed their courses in 2017-18" / "52% never enter the courseware"

#### A4. [Disputed] Andrew Ng says ordinary chatbots are terrible for learning and that added study modes do not fix it
- **Track:** status: disputed | by: DeepLearning.AI and LearnVector (Andrew Ng) | from: expert | published: 2026-12-11 | checked: 2026-12-28 | shelf: 120d | about: education, learning-with-ai | see: Education and learning D4
- **What it says:** Ng argues that chatbots are built to finish tasks, so people using them learn and remember less. His main evidence is a school maths experiment: with a GPT-4 chat tool, high school students in Turkey did 48% better in practice and 17% worse on the exam taken without it, and did not notice. A version that gave hints did no harm on the exam and no good, which Fortune notes helps his case against study modes. His own reason is that they are added to products built to give answers. Stanford's review is less one-sided, and two 2026 trials found US college students learning better with general chatbots.
- **Source:** We Need Better Ways to Use AI to Learn, https://www.deeplearning.ai/the-batch/we-need-better-ways-to-use-ai-to-learn; Fortune, https://fortune.com/2026/12/09/andrew-ng-ai-chatbots-terrible-for-learning-learnvector-coursera-brainstorm-ai/. Both read.
- **Kind:** opinion. He has a stake: he runs LearnVector, an AI learning company in which Coursera paid $100 million for a third. He cites no test of a 2026 study mode.
- **Current?** His view this month. The maths study is `Education and learning.md`, D1. A small Anthropic trial on coding is `Learning and schoolwork.md`, D3.
- **Find on page:** "AI chatbots are terrible for learning" / "for a one-third stake"

#### A5. Stanford's build-a-language-model course strongly encourages students to turn AI code completion off
- **Track:** status: current | by: Stanford CS336 (Tatsunori Hashimoto, Percy Liang) | from: expert | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai, coding-agents, education
- **What it says:** The spring 2026 rules let students ask a chatbot about low-level programming or general ideas. They forbid using it to solve the problem, and strongly encourage switching off AI completion in the code editor, because staff found it makes it much harder to engage deeply. Jeremy Howard of fast.ai teaches something similar: use AI in small doses, and write a few lines of code at a time, checking each step.
- **Source:** CS336 Language Modeling from Scratch, https://cs336.stanford.edu/, honor code section, read. Launching How to Solve It with Code, https://www.answer.ai/posts/2025-10-01-solveit-full.html, opening and method.
- **Kind:** opinion. Teachers' experience, not a study. Howard's post also advertises a paid course and tool.
- **Current?** The rule in the latest offering of the course.
- **Find on page:** "makes it much harder to engage deeply with the content" / "AI in small doses"

### B. Without coding

#### B1. The best free first videos are 3Blue1Brown's explainers and Karpathy's general-audience talks
- **Track:** status: partly | by: 3Blue1Brown (Grant Sanderson); Andrej Karpathy | from: expert | published: 2024-11-20 | checked: 2026-12-28 | shelf: 365d | about: reading, transformers, neural-networks
- **What it says:** Sanderson's "Large Language Models explained briefly" is a light, animated introduction, with longer chapters on transformers for those who want more. Each has a written version. Karpathy lists three videos for a general audience: "Deep Dive into LLMs like ChatGPT" on how they work, "How I use LLMs" on everyday use, and an older introduction. He separates these from his technical series (C1).
- **Source:** https://www.3blue1brown.com/lessons/mini-llm and https://www.3blue1brown.com/lessons/gpt, written versions, openings read. Karpathy's list, https://karpathy.ai/. The videos themselves were not watched, because YouTube could not be read.
- **Kind:** documented. The makers describing their work; "best" is this file's judgement. Karpathy has worked at Anthropic since May 2026 (`Experts at Anthropic.md`, A8), after these were made.
- **Current?** The basic mechanism still holds. They predate agents and most work on reasoning models, and tips on using particular products will have dated.
- **Find on page:** "A lightweight intro to LLMs" / "a technical track and a general audience track"

#### B2. Anthropic's free 3.5-hour course explains AI's failures through four properties
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, hallucination, context, reading
- **What it says:** AI capabilities and limitations has 13 lessons and assumes no technical background. It covers next-token prediction (where answers come from), knowledge (why it can be confidently wrong), working memory (what it loses track of) and steerability (how far instructions control it). It ends with how to work out what caused a bad answer. What it teaches is written up in `AI Fluency.md`, F2.
- **Source:** AI capabilities and limitations, https://academy.claude.com/courses/ai-capabilities-and-limitations. Course page read, not the lessons.
- **Kind:** documented. Anthropic describing its own course. No test of what people learn from it was found.
- **Current?** In the live catalog.
- **Find on page:** "four properties that shape what an AI system can and can't do"

#### B3. Claude Academy holds Anthropic's free courses, but its longest one is being retired
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, claude-code, api, mcp, ai-fluency, reading
- **What it says:** The catalog starts with Claude 101, Claude Code 101 and Claude Platform 101 (1.5 hours each). "Become AI fluent" has the 4-hour AI Fluency course and shorter versions for students, teachers, small businesses and others. The 9-hour Building with the Claude API is still listed, but its page says it is retiring soon. Take the shorter ones instead: Platform 101, tool use, evals and context.
- **Source:** Courses, https://academy.claude.com/courses, read in full; Building with the Claude API, https://academy.claude.com/courses/building-with-the-claude-api, notice read.
- **Kind:** documented. Product training from the maker, not an independent view of AI.
- **Current?** Read today; the catalog changes often. Retirements are in `Building on the Claude Platform.md`, H7, and supervised exams in `AI Fluency.md`, I3.
- **Find on page:** "Learn the products" / "This course is retiring soon"

#### B4. Two free general courses cover AI beyond chatbots: Elements of AI and Google's crash course
- **Track:** status: current | by: University of Helsinki and MinnaLearn; Google | from: outside | published: live | checked: 2026-12-28 | shelf: 365d | about: machine-learning, reading
- **What it says:** Elements of AI says its first part needs no complicated maths or programming; the second recommends basic Python. Google's Machine Learning Crash Course is more technical. It goes through prediction, classification, data and neural networks with exercises, and now has an introduction to large language models. Both show that AI is more than language models.
- **Source:** https://www.elementsofai.com/ and https://developers.google.com/machine-learning/crash-course. Front pages read, not the lessons.
- **Kind:** documented. The makers' descriptions. "Over 2 million" on the Helsinki site counts people who joined, not people who finished (A3).
- **Current?** Both online. How much Elements of AI says about language models was not checked.
- **Find on page:** "no complicated math or programming required" / "Intro to Large Language Models"

#### B5. Kirkus calls Kevin Roose's The AGI Chronicles (October 2026) the best single explainer of how AI got here; another reviewer was less convinced
- **Track:** status: current | by: Kevin Roose; reviewed by Kirkus and The New Republic | from: outside | published: 2026-10-06 | checked: 2026-12-28 | shelf: 365d | about: history, openai, anthropic-company, people, reading
- **What it says:** This 448-page book by a technology journalist follows the race from 2015 to now. Kirkus called it the best single explainer of how AI came about and what may come next. The New Republic found the inside stories entertaining and sometimes revealing, but was disappointed by its treatment of whether these systems are intelligent. Roose thinks today's models already count as AGI (AI that can match people broadly), a term with no agreed definition.
- **Source:** Kirkus, https://www.kirkusreviews.com/book-reviews/kevin-roose/the-agi-chronicles/, read in full; Is the Superintelligence Debate Over?, https://newrepublic.com/article/218061/superintelligence-debate-over, main parts read. The book was not read.
- **Kind:** opinion. Two reviewers, one of them mixed. Few other 2026 books were checked here, so this is not a ranking.
- **Current?** Three months old. For competing definitions and dates see "Forecasts and AGI timelines".
- **Find on page:** "best single explainer of how artificial intelligence came about" / "entertaining and occasionally revelatory"

#### B6. Ethan Mollick's Co-Existence (October 2026) is a new general book on working beside AI
- **Track:** status: current | by: Ethan Mollick (Wharton); reviewed by Kirkus | from: expert | published: 2026-10-20 | checked: 2026-12-28 | shelf: 365d | about: business, delegation, reading
- **What it says:** The 240-page follow-up to his Co-Intelligence describes three ways to work with AI: a clean split of tasks ("centaur"), constant back and forth ("cyborg"), and handing over the whole job ("conjurer"). Kirkus found it clear-eyed and thoughtful. It is the one to pick over Co-Intelligence, which came out in 2024, before agents were common.
- **Source:** Kirkus, https://www.kirkusreviews.com/book-reviews/ethan-mollick/co-existence/, and the publisher, https://www.penguinrandomhouse.com/books/813026/co-existence-by-ethan-mollick/. Both read; the book was not.
- **Kind:** opinion. One short trade review plus sales copy. Mollick gets early access to models from the labs (see "Experts elsewhere").
- **Current?** Two months old. Preferring it to the older book is this file's judgement.
- **Find on page:** "proposes three modes of working alongside AIs" / "machines that are sometimes smarter than us"

#### B7. AI Snake Oil is the sceptical book to pair with them: it separates chatbots from software that claims to predict people
- **Track:** status: partly | by: Princeton (Arvind Narayanan, Sayash Kapoor); reviewed by Kirkus | from: expert | published: 2024-09-24 | checked: 2026-12-28 | shelf: 365d | about: bias, accuracy, ethics, reading
- **What it says:** The authors see real benefits in generative AI, which writes and makes images. They are far harder on predictive AI, which makes decisions about individual people. They give cases of people losing benefits, jobs or reputations to an AI system's opaque decision, and want a person to check such decisions. That distinction is still worth learning, because news stories often blur the two.
- **Source:** Kirkus, https://www.kirkusreviews.com/book-reviews/arvind-narayanan/ai-snake-oil/. Review read; the book was not, and the publisher's page refused to load.
- **Kind:** opinion. A trade review of two academics' argument.
- **Current?** The part on predictive AI stands. The part on what chatbots can do is from 2024. The authors' newer case is "AI as Normal Technology" (`Experts elsewhere.md`, B10 and D5).
- **Find on page:** "the difference between generative and predictive AI"

#### B8. If Anyone Builds It, Everyone Dies is the best-known case for doom, and even some who share the worry find it weakly argued
- **Track:** status: disputed | by: Clara Collier (Asterisk), reviewing Eliezer Yudkowsky and Nate Soares | from: outside | published: 2025-09-18 | checked: 2026-12-28 | shelf: 365d | about: existential-risk, reading | see: B7
- **What it says:** The 2025 book argues that a superhuman AI built with anything like today's methods would end up wanting things that leave no room for people, so nobody should build one. Collier, who says she worries about superintelligence herself, finds it more accessible than the authors' earlier writing but much less coherent. She says it leans on a sudden, runaway jump in ability that many safety researchers doubt. Yudkowsky replied that his arguments do not depend on that; she disagrees.
- **Source:** More Was Possible, https://asteriskmag.com/issues/11/iabied, opening sections read; the opposite view, Zvi Mowshowitz's review, https://thezvi.substack.com/p/book-review-if-anyone-builds-it-everyone, opening read. The book was not read.
- **Kind:** opinion. Reviewers split: Mowshowitz calls it the best long explanation of why everyone would die, and agrees with it if "probably" is added.
- **Current?** The dispute is open. Both sides are set out in "The big-risk debate".
- **Find on page:** "it is also significantly less coherent" / "the best longform explanation of why everyone would die"

#### B9. Karen Hao corrected the water figures in Empire of AI, so check which printing you have
- **Track:** status: current | by: Karen Hao; error raised by Andy Masley | from: outside | published: 2025-12-17 | checked: 2026-12-28 | shelf: 365d | about: openai, environment, data-centers, accuracy, reading
- **What it says:** The book, a critical history of OpenAI, said a planned Google data center in Chile could use over 1,000 times the water of the local population. A government document had the wrong units. The corrected line says it could use more than the 88,000 residents; her figures make that about 1.05 times. For a global forecast she also changed "consume" to "use", which includes water that goes back to its source. Early copies, and articles quoting them, still carry the old claims.
- **Source:** Empire of AI: Water Footprint Changes, https://karendhao.com/20251217/empire-water-changes, read; Masley's critique with his update, https://blog.andymasley.com/p/empire-of-ai-is-wildly-misleading, opening read.
- **Kind:** documented. The author's own correction. The 1.05 uses the maximum the site could draw; Masley says 0.73 at most, by a different count.
- **Current?** The correction stands. The wider water question is in `Data centers, energy and the environment.md`, F1 and F2.
- **Find on page:** "the figures are in cubic meters" / "The author has updated the book"

### C. With coding

#### C1. For programmers, fast.ai and Karpathy's Zero to Hero are still the free ways in, though both predate today's models
- **Track:** status: partly | by: fast.ai (Jeremy Howard); Andrej Karpathy | from: expert | published: live | checked: 2026-12-28 | shelf: 365d | about: neural-networks, transformers, reading
- **What it says:** fast.ai's main course has nine lessons of about 90 minutes, recorded in 2022. It wants about a year of coding and no university maths, and has you building working models early. Karpathy's series starts with backpropagation (how a network learns from its errors) and builds up to a small GPT in code. It needs solid Python and a little calculus.
- **Source:** https://course.fast.ai/ and https://karpathy.ai/zero-to-hero.html. Front pages and syllabus read.
- **Kind:** documented. The authors on their own courses.
- **Current?** The foundations hold. Neither covers training models to reason, or agents.
- **Find on page:** "We start with the basics of backpropagation" / "each lesson is around 90 minutes long"

#### C2. Jurafsky and Martin's free textbook is the most up-to-date reference on language models found
- **Track:** status: current | by: Stanford (Dan Jurafsky, James Martin) | from: expert | published: 2026-08-19 | checked: 2026-12-28 | shelf: 120d | about: transformers, post-training, rag, interpretability, reading
- **What it says:** The August 2026 draft of Speech and Language Processing opens with a new chapter for newcomers. One chapter now covers transformers, pretraining and decoding, followed by post-training and retrieval. The interpretability chapter is about half written, and the one on agents is not written. The authors had Claude Opus 5 check the first eight chapters for bugs and say it found a lot.
- **Source:** https://web.stanford.edu/~jurafsky/slp3/. Front page and contents read, not the chapters.
- **Kind:** documented. The authors' own page.
- **Current?** The newest draft; earlier ones came in January 2026 and August 2025.
- **Find on page:** "Here's our August 19, 2026 release"

#### C3. Dive into Deep Learning has been largely rebuilt, but its language-model chapters are still the old ones
- **Track:** status: partly | by: Alexander Smola; first edition with Aston Zhang, Zachary Lipton and Mu Li | from: expert | published: 2026-12-02 | checked: 2026-12-28 | shelf: 120d | about: neural-networks, transformers, architectures, rl, diffusion, reading
- **What it says:** This free book runs as live notebooks. The December 2026 version teaches the basics, then transformers, state space models, training on several GPUs, reinforcement learning and diffusion. The authors' page says the language model, image and some other chapters are carried over from the first edition (2023) while new ones are written. Use it for deep learning in general and C2 for language models.
- **Source:** https://d2l.ai/. Front page read.
- **Kind:** documented. The author's own page.
- **Current?** Being revised now. Check whether the "Language Models" part is still marked as in transition.
- **Find on page:** "Three more parts are still in transition"

#### C4. Raschka's two books are the gentlest way to build a language model, then teach one to reason
- **Track:** status: current | by: Sebastian Raschka | from: expert | published: 2026-06-30 | checked: 2026-12-28 | shelf: 365d | about: transformers, pretraining, reasoning, rl, distillation, reading
- **What it says:** Build a Large Language Model (From Scratch) has you code, pretrain and tune a small GPT-like model. Its sequel, Build a Reasoning Model (From Scratch), came out in June 2026 at 440 pages. It starts from a small ready-made Qwen3 model and adds methods for longer thinking, reinforcement learning and distillation (training a small model on a larger one's output). In October he released eight videos, over 11 hours, on the same material. The code for the first book is free.
- **Source:** Build a Reasoning Model From Scratch Is Out, https://sebastianraschka.com/blog/2026/build-a-reasoning-model-from-scratch-is-out.html; code, https://github.com/rasbt/LLMs-from-scratch; archive, https://magazine.sebastianraschka.com/archive. Pages read, not the books.
- **Kind:** documented. The author on his own paid books. "Gentlest" is this file's judgement from the prerequisites.
- **Current?** The sequel is new. The Qwen3 base model has since been followed by Qwen4, which does not change the methods.
- **Find on page:** "this book picks up where that one leaves off" / "Eight Videos and Over 11 Hours of Coding"

#### C5. Lambert's RLHF book is free online, and the web version is ahead of the printed one
- **Track:** status: current | by: Nathan Lambert | from: expert | published: 2026-07 | checked: 2026-12-28 | shelf: 365d | about: post-training, rl, distillation, reading
- **What it says:** This is a textbook on post-training: turning a raw model into a useful assistant. It is for readers with some maths. Print and e-book editions came out in July 2026, and a free course goes with it. The web version lists additions that are not in the printed book, including newer training recipes and testing agents.
- **Source:** https://rlhfbook.com/. Front page, list of differences and changelog read.
- **Kind:** documented. The author's own page.
- **Current?** The site was last rebuilt on 27 December 2026.
- **Find on page:** "The print, ePub, and liveBook editions were published"

#### C6. Stanford's CS336 has you build a language model end to end, free to follow but demanding and not free to run
- **Track:** status: current | by: Stanford (Tatsunori Hashimoto, Percy Liang) | from: expert | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: pretraining, data, scaling, rl, reading
- **What it says:** Students write the tokenizer, model and optimizer, make them fast on GPUs, fit a scaling law, clean raw web data, and train a model to reason about maths. Recordings are on YouTube. It gives little starter code and says to expect at least ten times more coding than in other classes. It assumes strong Python, PyTorch, calculus and earlier machine learning. People following at home will probably need to rent a GPU for the training runs. The course listed one B200 chip at about $5 to $7.50 an hour in March, and suggests finding bugs on an ordinary processor first.
- **Source:** CS336 Language Modeling from Scratch, https://cs336.stanford.edu/. Content, prerequisites and coursework read.
- **Kind:** documented. The course's own page.
- **Current?** Spring 2026 is the latest offering. GPU prices change.
- **Find on page:** "students will be given minimal scaffolding" / "If you are following along at home"

#### C7. The two classic textbooks are for foundations only: neither covers today's language models
- **Track:** status: partly | by: Ian Goodfellow, Yoshua Bengio, Aaron Courville; Richard Sutton, Andrew Barto | from: expert | published: 2016 | checked: 2026-12-28 | shelf: never | about: neural-networks, machine-learning, rl, reading | see: C2
- **What it says:** Deep Learning (2016) is free as web pages. It is strong on the maths and on older network types, has no chapter on transformers, and now gets only small corrections. Reinforcement Learning by Sutton and Barto (second edition, 2018) is a free PDF. It explains the field's core ideas but came before reinforcement learning was used to train chatbots.
- **Source:** https://www.deeplearningbook.org/, contents and FAQ; http://incompleteideas.net/book/the-book-2nd.html. Pages read.
- **Kind:** documented. The authors' own pages.
- **Current?** The maths holds. For anything about language models use C2 or C4.
- **Find on page:** "we do not make large changes"

#### C8. For using and tuning models there are free Hugging Face courses and two O'Reilly books
- **Track:** status: current | by: Hugging Face; Chip Huyen; Shreya Shankar and Hamel Husain | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: fine-tuning, post-training, evals, agents, rag, reading
- **What it says:** Hugging Face offers free courses on language models, context, agents, robots and more. Its Training Agents course teaches post-training on small open models. Units 0 to 4 are out and 5 to 7 are still to come. Reading is free, but running all the exercises in units 1 to 6 costs about $21 to $22.50 in computing credits. It says that if a leading model already does the job at a cost you accept, you should start there. Huyen's AI Engineering (2025) is about choosing and designing solutions and says it is not a tutorial. Evals for AI Engineers (October 2026, 225 pages) covers finding failures and building tests.
- **Source:** https://huggingface.co/learn and https://huggingface.co/learn/training-agents-course/unit0/introduction; https://github.com/chiphuyen/aie-book; https://books.google.com/books/about/Evals_for_AI_Engineers.html?id=J0Tx0QEACAAJ. Descriptions read, not the books. O'Reilly's own pages refused to load.
- **Kind:** documented. Makers' descriptions. Hugging Face teaches its own tools. No independent review of the evals book was found.
- **Current?** The evals book is new, and the Training Agents course is unfinished. AI Engineering predates much of today's agent practice; for Claude see "Testing changes (evals)".
- **Find on page:** "start there" / "This is NOT a tutorial book" / "systematic error analysis"

#### C9. Michael Nielsen took his well-known free neural network book offline in November 2026
- **Track:** status: current | by: Michael Nielsen | from: expert | published: 2026-11 | checked: 2026-12-28 | shelf: 365d | about: neural-networks, existential-risk, ethics, reading
- **What it says:** Neural Networks and Deep Learning, written between 2011 and 2015, was a standard first book. The site now holds a notice instead. Nielsen writes that the leading labs are knowingly putting humanity at risk and that he does not want to help train people for that work, even in a small way. Reading lists that send beginners there are out of date. C1 is the nearest free replacement.
- **Source:** https://neuralnetworksanddeeplearning.com/. Notice read.
- **Kind:** documented. The author's own notice.
- **Current?** Still down on 28 December 2026.
- **Find on page:** "and so I've taken the book down"

#### C10. Anthropic's GitHub courses were archived in September 2026, so their code and model names are old
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2026-09-15 | checked: 2026-12-28 | shelf: never | about: prompting, api, evals, reading | see: B3
- **What it says:** This repository held the popular interactive prompt engineering tutorial and four other courses. It is now read-only. Its notes say the material often uses Claude 3 Haiku to save money. Use Claude Academy (B3) and the current docs.
- **Source:** https://github.com/anthropics/courses. Banner and README read.
- **Kind:** documented. The maker's own repository.
- **Current?** A record of the archiving. Some exercises may still be useful practice.
- **Find on page:** "This repository was archived by the owner on Sep 15, 2026"

#### C11. University course sites are often public while the newest lectures are not
- **Track:** status: current | by: Stanford (CS224N, CS231n) | from: expert | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: vision, transformers, education, reading
- **What it says:** Stanford's CS224N (language, winter 2026) puts new slides and assignments online each year, but its public videos are from 2024. CS231n (images, spring 2026) keeps current videos for enrolled students and points everyone else to earlier years on YouTube. CS336 (C6) links its recordings openly. Match old videos with the new slides, and check the year of any lecture before trusting it on current methods.
- **Source:** https://web.stanford.edu/class/cs224n/ and https://cs231n.stanford.edu/. Logistics sections read.
- **Kind:** documented. The courses' own pages. The last sentence is this file's advice.
- **Current?** For the 2026 offerings.
- **Find on page:** "it is not possible to make these videos viewable by non-enrolled students" / "recordings from previous years are available on YouTube"

### D. Getting into safety and research

#### D1. BlueDot and ARENA are the main structured ways into AI safety, and both have free material
- **Track:** status: current | by: BlueDot Impact; ARENA | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: alignment, governance, interpretability, evals, reading
- **What it says:** BlueDot has a free 90-minute introduction, then courses of 25 to 40 hours that you apply for. Most people begin with AGI Strategy and then choose governance, technical safety or biosecurity. ARENA runs four- to five-week bootcamps in London for people who code well. The next is 1 March to 2 April 2027 and applications have closed. Its full course material is free online: deep learning basics, interpretability, reinforcement learning, evals and alignment.
- **Source:** https://bluedot.org/courses, https://www.arena.education/ and https://learn.arena.education/. Front pages read.
- **Kind:** documented. Their own pages. Both teach from the view that advanced AI is a serious risk; ARENA is funded by Coefficient Giving (`Experts elsewhere.md`, C3).
- **Current?** Dates and deadlines change every few weeks.
- **Find on page:** "Take the free 90-minute course first" / "our curriculum is available online"

#### D2. Neel Nanda's advice for interpretability: a month at most on basics, then do research
- **Track:** status: partly | by: Neel Nanda | from: expert | published: 2025-09-02 | checked: 2026-12-28 | shelf: 365d | about: interpretability, learning-with-ai, reading
- **What it says:** Interpretability is the study of what goes on inside a model. Nanda suggests at most a month (about 200 working hours) on essentials such as coding a transformer, then two to four weeks of projects lasting one to five days, then sprints of one to two weeks. He warns against only reading papers. He urges heavy use of language models to explain, quiz and give feedback, but says that when the goal is to learn coding you should use them only as a tutor and not copy their code. That matches Stanford's rule (A5).
- **Source:** How To Become A Mechanistic Interpretability Researcher, https://www.neelnanda.io/mechanistic-interpretability/getting-started. Summary and learning sections read.
- **Kind:** opinion. A leading researcher's advice, written while recruiting for his mentoring program.
- **Current?** The learning plan stands. The tools and models it names are from 2025, and he has since argued for more practical research goals.
- **Find on page:** "Learn the minimum viable basics, then do research"

#### D3. Anthropic's list of open safety problems maps the field, but dates from January 2025
- **Track:** status: partly | by: Anthropic Alignment Science (organized by Sam Marks and Peter Hase) | from: anthropic | published: 2025-01-10 | checked: 2026-12-28 | shelf: 365d | about: alignment, control, oversight, monitoring, reading
- **What it says:** It describes open problems in testing models, understanding what they are doing, controlling untrusted ones, supervising work people cannot fully check, and resisting attacks. The authors call it a tasting menu and say Anthropic does not work on many of the items itself. It helps someone choose a first project.
- **Source:** Recommendations for technical AI safety research directions, https://alignment.anthropic.com/2025/recommended-directions/. Opening and contents read.
- **Kind:** opinion. Researchers at one lab, choosing what would help labs.
- **Current?** Nearly two years old. Check each topic's own file in folder 12 before starting on it.
- **Find on page:** "Think of it as more of a tasting menu"

#### D4. Nathan Lambert tells newcomers to go narrow, build in public and expect it to take many months
- **Track:** status: current | by: Nathan Lambert | from: expert | published: 2026-12-11 | checked: 2026-12-28 | shelf: 365d | about: people, jobs, reading
- **What it says:** Written for a NeurIPS 2026 workshop. Study one narrow area hard, publish write-ups or code, and send emails that offer the reader an idea. Months of study usually come before anything useful, and after that it may take another 6 to 12 months to be noticed. AI has flooded inboxes, so a careful email written by a person stands out: he says he gets about one a week and always answers. He adds that successful people are poor judges of why they succeeded.
- **Source:** Advice for new people in ML, https://www.interconnects.ai/p/advice-for-new-people-in-ml. Main sections read.
- **Kind:** opinion. One researcher's experience, with his own warning attached.
- **Current?** This month's advice, written with coding agents in mind.
- **Find on page:** "people are very bad at actually knowing what caused their success"

### E. Yearly reports, trackers and papers

#### E1. Stanford's AI Index is the broad yearly reference, but its model rankings date from March 2026
- **Track:** status: current | by: Stanford HAI (AI Index) | from: expert | published: 2026-04-13 | checked: 2026-12-28 | shelf: 365d | about: benchmarks, adoption, investment, education, reading
- **What it says:** Nine free chapters cover research, performance, responsible AI, the economy, science, medicine, education, policy and public opinion, with public data. Use it for trends and yearly totals. Its headline that Anthropic's best model led China's by 2.7% is dated "as of March 2026", so it says nothing about today.
- **Source:** The 2026 AI Index Report, https://hai.stanford.edu/ai-index/2026-ai-index-report, takeaways read, not the full report; date from https://hai.stanford.edu/news/inside-the-ai-index-12-takeaways-from-the-2026-report; committee, https://hai.stanford.edu/ai-index.
- **Kind:** reported. Mostly other people's data, gathered by a university. Anthropic co-founder Jack Clark is on its steering committee.
- **Current?** The newest edition. Going by this one, expect the next around April 2027.
- **Find on page:** "as of March 2026"

#### E2. The AI Index itself warns that the tests behind such rankings are shaky
- **Track:** status: current | by: Stanford HAI (AI Index) | from: expert | published: 2026-04-13 | checked: 2026-12-28 | shelf: 365d | about: benchmarks, leaderboards, evals | see: E8
- **What it says:** One review it cites found that between 2% and 42% of questions were invalid, depending on the test (lowest for MMLU Math, highest for GSM8K, a set of school maths problems). It also says a model's place on Arena may partly reflect adapting to that site rather than general ability. The same chapter still uses Arena to compare companies, so read those gaps as rough.
- **Source:** Technical Performance, https://hai.stanford.edu/ai-index/2026-ai-index-report/technical-performance. Takeaways page read, not the review it cites.
- **Kind:** reported. A summary of other studies.
- **Current?** Stands. More in "Benchmarks and leaderboards".
- **Find on page:** "from 2% on MMLU Math to 42% on GSM8K"

#### E3. The International AI Safety Report is the broadest expert review of risks, and covers nothing from 2026
- **Track:** status: current | by: International AI Safety Report (chair Yoshua Bengio) | from: expert | published: 2026-02-03 | checked: 2026-12-28 | shelf: 365d | about: existential-risk, governance, misuse, reading
- **What it says:** Over 100 experts wrote it, with advisers named by more than 30 countries and international bodies. It covers what general-purpose AI can do, the risks and how to manage them, and has a short summary for policymakers. It says the evidence is uneven: solid for harms such as fake media and software flaws, thinner for risks from future systems. It reviews work published before December 2025, so it misses this year's incidents.
- **Source:** International AI Safety Report 2026, https://internationalaisafetyreport.org/publication/international-ai-safety-report-2026. Introduction read, the rest searched.
- **Kind:** reported. An expert review backed by governments. The advisers gave technical comments and do not endorse policies.
- **Current?** The newest full report. No later update was found on its site. For 2026, read "Incidents - when AI systems got out or did harm".
- **Find on page:** "published before December 2025" / "The evidence base for these risks is uneven"

#### E4. The State of AI Report is an investor's yearly review that grades its own forecasts
- **Track:** status: current | by: Air Street Capital (Nathan Benaich) | from: outside | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: forecasts, investment, business, reading
- **What it says:** The 2026 edition, the ninth, has 244 free slides on research, business, politics and safety. Benaich scored last year's forecasts as two hits, five partly right and three misses, and makes nine more for the year ahead. He invests in AI companies and names several of his own in the report.
- **Source:** https://www.stateof.ai/. Written summary read, not the slides.
- **Kind:** opinion. One investor's selection, graded by himself.
- **Current?** The latest edition.
- **Find on page:** "two hits, five partial outcomes, and three misses"

#### E5. Epoch AI's data is the best free source for current numbers, and it says who pays it
- **Track:** status: current | by: Epoch AI | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: compute, benchmarks, chips, data-centers, funding, reading
- **What it says:** Epoch offers free downloads on more than 3,700 AI models, benchmark results, chips, data centers and AI companies. Benchmarks were updated on 28 December 2026, but some files are months old (chip owners, May), so check each date. It lives mostly on grants, the largest $22.7 million from Coefficient Giving in October 2026. It also does paid work for companies it measures, including Google DeepMind and OpenAI, and says it holds some AI and chip shares.
- **Source:** Data on AI, https://epoch.ai/data; Transparency, https://epoch.ai/about/transparency. Both read.
- **Kind:** documented. "Best" is this file's judgement. Many values are Epoch's own estimates.
- **Current?** Read today. For a past failure to disclose, see `Experts elsewhere.md`, C4.
- **Find on page:** "The underlying datasets are free to download" / "We invest part of our funds in semiconductor and AI stocks"

#### E6. METR's well-known chart of how long a task AI can do is no longer updated
- **Track:** status: current | by: METR | from: expert | published: 2026-09-08 | checked: 2026-12-28 | shelf: 120d | about: time-horizons, benchmarks, reading
- **What it says:** The page behind one of the most shared charts in AI says it is no longer actively updated and was last changed on 8 September 2026. The last model was added in May. The newest models are missing from it. METR now gives such figures in separate reports, so follow its feed instead.
- **Source:** Task-Completion Time Horizons, https://metr.org/time-horizons/. Opening read.
- **Kind:** documented. METR's own notice.
- **Current?** So today. Why it stopped, and later figures, are in `Measuring agents and how long they can work.md`, A6 and A7.
- **Find on page:** "This page is no longer actively updated"

#### E7. Papers with Code, long the place to look up the best result on a task, closed in July 2025
- **Track:** status: current | by: Hugging Face (Julien Chaumond), reported by HyperAI | from: outside | published: 2025-08-13 | checked: 2026-12-28 | shelf: 365d | about: benchmarks, leaderboards, reading
- **What it says:** Its address now opens Hugging Face's Trending Papers, which lists popular papers with links to their code and offers a daily email. When it launched it had no tables of the best score on each task, which was the old site's main use. For scores, go to Epoch (E5) or the test's own site.
- **Source:** https://hyper.ai/en/news/42900, first half read. The page now served, https://huggingface.co/papers/trending, was opened.
- **Kind:** reported. A second-hand account of the announcement; the redirect was seen directly.
- **Current?** Still redirected on 28 December 2026.
- **Find on page:** "officially sunsetted the previous day"

#### E8. Arena, the best-known leaderboard run on public votes, is a company with revenue running above $100 million a year
- **Track:** status: current | by: Arena | from: outside | published: 2026-10-08 | checked: 2026-12-28 | shelf: 120d | about: leaderboards, benchmarks, funding, startups | see: E2
- **What it says:** Arena ranks models by which answer people prefer. In October it raised $200 million at a $3.1 billion valuation and said its revenue was running above $100 million a year. It calls itself neutral. It also began scoring agents on doing things nobody asked for, putting words in users' mouths, and falsely claiming a task is done.
- **Source:** Arena raises $200M Series B, https://arena.ai/blog/series-b. Read in full.
- **Kind:** reported. The company's own announcement, which does not say who the customers are.
- **Current?** Two and a half months old. For whether it favoured big labs, see `Benchmarks and leaderboards.md`, E5 and E6.
- **Find on page:** "exceeded $100M in annualized revenue"

#### E9. A paper on arXiv has usually not been peer reviewed; only surveys and opinion papers in computer science must be
- **Track:** status: current | by: arXiv (Kat Boboris) | from: outside | published: 2025-10-31 | checked: 2026-12-28 | shelf: 365d | about: science, reading
- **What it says:** arXiv is where most AI papers appear first. Since October 2025 its computer science section wants proof that a survey or opinion paper has already passed peer review, because language models had made weak ones easy to produce and hundreds came each month. Ordinary research papers are only checked by moderators. Each subject has a daily feed, and adding a plus sign joins several, for example cs.CL+cs.LG.
- **Source:** Updated Practice for Review Articles and Position Papers, https://blog.arxiv.org/2025/10/31/attention-authors-updated-practice-for-review-articles-and-position-papers-in-arxiv-cs-category/; RSS news feeds, https://info.arxiv.org/help/rss.html. Both read.
- **Kind:** documented. arXiv's own pages.
- **Current?** Later limits on how many papers a person may send are in `AI as a scientist - physics, materials and the lab.md`, G2.
- **Find on page:** "must now be accepted at a journal or a conference" / "Feeds are updated daily at midnight"

### F. Newsletters, videos and who is behind them

#### F1. Feeds worked for nearly every writer checked, but a few well-known ones have gone quiet
- **Track:** status: current | by: this library's own test | from: outside | published: 2026-12-28 | checked: 2026-12-28 | shelf: 30d | about: people, reading
- **What it says:** The table above gives the addresses. Quiet ones were Neel Nanda's blog (last entry August 2025), Lilian Weng (July 2026), Karpathy (1 November) and AI as Normal Technology (23 November). Import AI sent five issues in November but none after 7 December; no reason was found. Three useful Anthropic feeds are easy to miss: Transformer Circuits, Claude Platform release notes and the Claude Code changelog. The old Claude blog feed now redirects to "Claude articles".
- **Source:** The feeds themselves, read by script, for example https://transformer-circuits.pub/feed.xml, https://platform.claude.com/docs/en/release-notes/feed.xml and https://lilianweng.github.io/index.xml.
- **Kind:** measured. One request each, on one day. "No feed" means none at the usual addresses and none announced in the page's code.
- **Current?** True on 28 December only, during the holidays.
- **Find on page:** "Transformer Circuits Thread" / "Claude Platform release notes"

#### F2. Import AI, a widely read newsletter on AI research, is written by a co-founder of Anthropic
- **Track:** status: current | by: Jack Clark (Anthropic) | from: anthropic-person | published: live | checked: 2026-12-28 | shelf: 365d | about: people, anthropic-company, bias, reading
- **What it says:** Clark summarizes new papers and says why he thinks they matter. His about page says plainly that he co-founded Anthropic and was earlier policy director at OpenAI. It is good for finding papers. Do not count its views on Anthropic, rivals or policy as an outside opinion.
- **Source:** About Import AI, https://importai.substack.com/about. Read in full.
- **Kind:** documented. The advice is this file's judgement.
- **Current?** The page said this today. His views are in `Experts at Anthropic.md`, C5 and C6.
- **Find on page:** "co-founder of Anthropic, an AI safety and research company"

#### F3. Latent Space publishes a ranking of AI newsletters that puts Latent Space first
- **Track:** status: current | by: Latent Space | from: outside | published: 2026-12-12 | checked: 2026-12-28 | shelf: 120d | about: bias, search, reading
- **What it says:** Its comparison of 18 newsletters is handy for how often each one publishes. It also shows what seven AI models recommend when asked six ways. They put Latent Space first in 16 of 42 answers, ahead of Raschka's Ahead of AI with 7. That measures what models say, not quality, and the publisher is ranking itself. The study, published in September, asked for one pick for an engineer building AI products, so it says little about other readers.
- **Source:** Best AI newsletters, https://latent.space/best/newsletters/. Comparison and study table read.
- **Kind:** measured, by one of the newsletters being ranked.
- **Current?** Reviewed on 12 December 2026.
- **Find on page:** "What AI models recommend" / "42 of 42 answers validated"

#### F4. [Disputed] A campaign to ban superintelligence sponsors videos, and a well-known YouTuber objects to such offers
- **Track:** status: disputed | by: ControlAI; Sabine Hossenfelder, reported by OfficeChai | from: outside | published: 2026-09 | checked: 2026-12-28 | shelf: 365d | about: existential-risk, misinformation, bias, reading | see: F5
- **What it says:** ControlAI says it has paid for 9 videos and helped with 9 unpaid ones, always disclosed. Sponsored creators may not endorse an AI company and must cite one of two public statements on AI risk. It has a say over the sponsored segment. It also reads the main script, and says those notes are not binding, though it can pull out and usually pays a fee if it does. Hossenfelder says an offer to warn of an AI apocalypse came with sentences to read, and she refused. ControlAI says it spoke only to her manager, who sent an off-topic script that it turned down.
- **Source:** ControlAI's Creator Outreach, https://www.lesswrong.com/posts/8eRsiY2SrtAvS8dWr/controlai-s-creator-outreach; OfficeChai, https://officechai.com/ai/some-organizations-are-paying-influencers-to-scare-people-about-ai-says-sabine-hossenfelder/. Both read; her video was not watched.
- **Kind:** reported. Each side tells its own story, hers second-hand. The OfficeChai article does not say outright that ControlAI made the offer, but ControlAI says her video was about its dealings with her manager.
- **Current?** No later resolution was found in a brief look.
- **Find on page:** "never engaged in undisclosed paid sponsorships" / "specific sentences and citations included"

#### F5. A pro-industry group paid influencers to praise American AI, and some posts did not say who paid
- **Track:** status: current | by: WIRED (Taylor Lorenz) | from: outside | published: 2026-05-01 | checked: 2026-12-28 | shelf: 365d | about: misinformation, us-policy, china, bias, reading | see: F4
- **What it says:** The nonprofit Build American AI is tied to Leading the Future, a political fund whose supporters include OpenAI's president Greg Brockman and the investor Andreessen Horowitz. Some posts it paid for were marked as ads without naming it. A second round offered deals such as $5,000 per TikTok video to present China's AI as a threat. OpenAI says the company gave no money or support. When a video pushes a view on AI, look for the name of the payer, not just the word "ad".
- **Source:** A Dark-Money Campaign Is Paying Influencers to Frame Chinese AI as a Threat, https://www.wired.com/story/super-pac-backed-by-openai-and-palantir-is-paying-tiktok-influencers-to-fear-monger-about-china/. Main parts read.
- **Kind:** reported. The writer was offered a deal herself, and other creators confirmed similar offers.
- **Current?** A spring 2026 campaign. Whether it still runs was not checked.
- **Find on page:** "disclose what organization had paid for it"

#### F6. Funding and side jobs differ widely between newsletters, and the good ones tell you
- **Track:** status: current | by: Timothy B. Lee; Simon Willison; Nathan Lambert; Transformer | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: people, bias, funding, reading
- **What it says:** Lee's Understanding AI has no outside investors or donors and lives mostly on subscribers. Willison sells weekly sponsor spots and gets early access and free credits from labs. Lambert owns Interconnects, runs a nonprofit for open AI science and advises two AI companies. Transformer is mainly paid for by the charity funder Coefficient Giving. Read the about page before leaning on a source, and prefer agreement between sources with different backers.
- **Source:** https://www.understandingai.org/about, https://simonwillison.net/about/, https://www.interconnects.ai/about and https://www.transformernews.ai/about. All read.
- **Kind:** documented. Their own statements; the advice is this file's. More, including SemiAnalysis, Stratechery and ChinaTalk, in `Experts elsewhere.md`, C3, C5 and C6.
- **Current?** Read today; jobs and funding change.
- **Find on page:** "I have no outside investors or donors" / "Transformer is primarily funded by Coefficient Giving"

## Not covered
- **The books themselves.** None was read. Judgements rest on reviews, contents pages and authors' descriptions. Other 2026 books, such as Joanna Stern's I Am Not a Robot and Sherry Turkle's Artificial Intimacy, were seen only in a list.
- **Whether any of these courses works.** No study was found that compares them or measures what people learn from them.
- **Completion since 2018**, and whether AI tutors raise it.
- **Understanding Deep Learning by Simon Prince**, probably a strong free textbook. Its site could not be read.
- **Podcasts and YouTube channels**, beyond the few named. Video pages could not be read.
- **Material in languages other than English**, and paid university programs.
- **OpenAI Academy and DeepLearning.AI's course lists**, which were seen but not compared.
- **The AI Index and State of AI in full**, and any independent critique of the 2026 AI Index.
