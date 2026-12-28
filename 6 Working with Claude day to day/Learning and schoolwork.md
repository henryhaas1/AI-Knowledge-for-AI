# Learning and schoolwork

This file covers what Anthropic says about using Claude to learn and to do school projects: the AI Fluency for students course, how to disclose AI use (the "AI diligence statement"), Learning mode and the study visuals, Anthropic's research on students and learning, the parts of the teacher courses that show a student what good use looks like, the Academy study and research walkthroughs, and the Research feature. It matters for any project run with Claude because the same choice runs through all of them: is Claude doing the work, or helping you get better at it? A history paper, a physics project or an app you are learning to build each go better when you decide that on purpose, set Claude up to match, check its work against something outside the chat, and can explain every part of what you hand in. The general 4D framework (Delegation, Description, Discernment, Diligence) is in "AI Fluency.md", and detailed prompting is in "Prompting.md". This file covers only how they apply to learning and schoolwork.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

## In short

As of 2026-12-28.

1. **Before you open Claude, decide what the work is meant to teach you, and do that part yourself.** Anthropic's student course starts here, and also suggests deciding ahead what you will never hand over. (B1, B2, B10, E5)
2. **Try first, then ask Claude where your attempt goes wrong.** In one university maths course, early access to AI tools raised homework scores but brought no detectable gain on the next exam. In Anthropic's own small trial of programmers, those who handed the coding to AI scored low on a quiz straight afterwards, while those who asked for explanations scored higher; that is a link, not proof of cause. Trying first is sensible, but trials have not shown that it reliably helps. (D3, D8; `Education and learning.md`, D4)
3. **Tell Claude to coach you, and keep it to that.** Say what you already understand and the exact point where you get lost, and ask for questions and hints. Anthropic describes a Learning mode, but no help article found says how to turn it on, so write the instruction yourself and test that it holds. (A4, B3, B8, F4, F5)
4. **End each session with three questions:** can I explain this to someone, could I solve a similar problem without AI, and do I know why it works? (B4)
5. **Check key facts, quotes and diagrams against something outside the chat.** This is hardest when the subject is new to you, which is when you are studying it. Compare any quote you rely on with the original, word for word. (B5, D4, F2, G4)
6. **Follow your school's AI rules, and keep a log as you go.** Note what Claude did, what you kept, changed or rejected, and how you checked it. That makes an honest statement easy to write, and you should be able to explain every part of what you hand in. (A6, B6, C1, C2, E1)
7. **Ask for something you can move, and guess before you try it.** Claude can draw interactive diagrams and quizzes in a chat, on the web and desktop but not on phones. Save the ones you want to keep. (F1, F3, F14)
8. **For a paper, use Research to find your way in, not to replace the reading.** It needs a paid plan. Give it your outline and allow 5 to 15 minutes, or up to 45 for a hard question. On the web and desktop it can also search accounts you have connected, without asking each time. (G1, G9)
9. **Keep one Project for each class or assignment,** holding your goals, the school's AI policy, the rubric and your sources. Anthropic gives no official setup; this one is pieced together from several pages. (B7, F8, F9, H1)
10. **A personal Claude account is only for people 18 and over.** School use is no exception, and an account that looks like a younger person's can be disabled until an age check is passed. Claude for Teachers is for educators, not students. The separate accounts some universities provide have their own rules. (A1, A2, A6)

## Contents

- Findings
  - A. Who can use what: access, Learning mode, learning styles; A6 added on 28 December 2026
  - B. Learning versus outsourcing (AI Fluency for students); B12 added after first check, B13 on 28 December 2026
  - C. Telling people how you used AI (the AI diligence statement)
  - D. Anthropic's research on students, learning and checking; D8 is an outside trial
  - E. What teachers are told, read from the student's side
  - F. Study tools: inline visuals and the Academy study walkthroughs; F13 and F14 added after first check
  - G. Research, sources and literature reviews; G7 added after first check, G8 and G9 on 28 December 2026
  - H. Setting up a class or school project
- Changes since the 31 October research
- Where sources disagree
- What first-party sources don't cover
- Sources

## Findings

### A. Who can use what: access, Learning mode, learning styles

#### A1. Anthropic's consumer Claude is for people 18 and older
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2025-10-08 | checked: 2026-12-28 | shelf: 120d | about: children, claude-app, learning-with-ai

- **What it says:** Anthropic's Consumer Terms (effective 8 October 2025) say you must be at least 18, or the minimum age to consent in your location if that is higher, to use the services. They make no exception for minors or schools. Two help articles say the same thing: all users must be at least 18 to create and use a Claude account, and you confirm you are 18 or over during sign-up. Anthropic's safety systems look for signs that someone under 18 may be using Claude, and Anthropic will disable accounts based on signs of minor activity. The notification email then holds a verification link through a company called Yoti (face age estimate, ID photo, or a Yoti Digital ID), and the account is reinstated if the check is passed. Separately, in certain US states new laws require app stores to verify users' ages and share them with app developers. Someone the app store lists as under 18 may then be unable to create an account or sign in on the Claude mobile app. This is being rolled out state by state, and a parent or guardian may have set the age when the store account was created. Neither article names an exception for students or schools.
- **Source:** "Consumer Terms of Service", https://www.anthropic.com/legal/consumer-terms (effective 8 October 2025); "Minimum age requirement access restriction", https://support.claude.com/en/articles/13117299-minimum-age-requirement-access-restriction (dated 16 March 2026); "Age assurance on Claude", https://support.claude.com/en/articles/15171100-age-assurance-on-claude (dated 18 May 2026). All read 9 November 2026.
- **Kind:** Legal terms; support articles
- **Current?** Current. **28 December 2026:** The 18+ rule is unchanged, but the age-check article, updated since, now names two checking companies, Yoti or Persona, and says you may be asked for an ID if the selfie check needs more information.
- **Find on page:** "You must be at least 18 years old or the minimum age"; "third-party age verification providers, Yoti or Persona"
- **Bears on:** The Consumer Terms and both help articles set 18 (or a higher local age) as the minimum for consumer Claude, with no exception for school use. The education offerings below don't open a route for students either (see A2 and A3). (helper's inference: no first-party page found offers one.)

#### A2. The K-12 offerings are for teachers, not students
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-07-14 | checked: 2026-12-28 | shelf: 120d | about: education, children, privacy

- **What it says:** Claude for Teachers (launched 14 July 2026) is free for verified US K-12 educators. The launch post says it is for educators only, "consistent with Claude's 18-and-over policy." It helps teachers plan lessons tied to state standards, adapt materials for different levels, and plan around common misconceptions. The news post's example of a daily task is reviewing each day's de-identified exit tickets every school day at 4 pm. The product page tells teachers to review and adjust quizzes and assessments before anything reaches students. It also says district and state policies decide whether and how educational data may be used. The 28 August 2026 update to the news post says Claude for Teachers is set up for FERPA to process student records, and that using identifiable student information needs the school's or district's authorization. The K-12 terms (effective 28 August 2026) allow use only by Customers (schools, districts, educators) for educational purposes, with a school's employees as its users. They say the services are not for consumer use and that Anthropic does not collect data directly from students. They never name students as users. The separate Academy tutorial "Claude for Teachers in action" shows a teacher whose routine runs every school day at four: Claude reads that day's lesson recording, says what worked, and drafts the next day's plan.
- **Source:** "Introducing Claude for Teachers", https://www.anthropic.com/news/claude-for-teachers (14 July 2026; updates 21 July and 28 August 2026); "Claude for Teachers", https://claude.com/solutions/teachers (undated, © 2026); "Terms of Service: US K-12", https://anthropic.com/legal/k12-terms (effective 28 August 2026); "Claude for Teachers in action", https://academy.claude.com/tutorials/claude-for-teachers-in-action (undated). All read 9 November 2026.
- **Kind:** News; product page; legal terms; Academy tutorial
- **Current?** Current. **28 December 2026:** Still for educators only; a 13 November 2026 update extended the free program for individual teachers through 30 July 2028. Schools and districts have had a separate offering since 28 August 2026.
- **Bears on:** A high-school student won't find a student mode in Anthropic's K-12 products. What the student sees from a teacher using Claude is the teacher's materials. (helper's inference)

#### A3. Claude for Education (universities) introduced Learning mode, which asks questions instead of giving answers, inside Projects
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2025-04-02 | checked: 2026-12-28 | shelf: 120d | about: education, claude-app, learning-with-ai

- **What it says:** Claude for Education launched on 2 April 2025 for universities (Northeastern, LSE, Champlain College at first). Its Learning mode "guides students' reasoning process rather than providing answers". It asks how the student would approach a problem, asks what evidence supports a conclusion, points to the core concept, and offers templates for research papers, study guides and outlines. It runs inside Projects, described as saved conversations where students organize their work around particular assignments or topics. A July 2025 follow-up added Canvas (LTI), Panopto lecture transcripts and Wiley content, and said conversations are private by default and excluded from AI training by default. Canvas LTI was available at once; Panopto and Wiley were described as rolling out over the following few weeks. The current higher-education page says Learning mode "works like a good tutor".
- **Source:** "Introducing Claude for Education", https://www.anthropic.com/news/introducing-claude-for-education (2 April 2025; metadata modified 14 October 2026); "Advancing Claude for Education", https://anthropic.com/news/advancing-claude-for-education (9 July 2025; modified 14 October 2026); "Claude for higher education", https://claude.com/solutions/education (undated, © 2026). Read 9 November 2026.
- **Kind:** News; product page
- **Current?** The April 2025 launch post is from the Claude 3.x era; the July 2025 follow-up came after Claude 4 (May 2025). The product page is current. **28 December 2026:** The higher-education page still describes a tutor-like Learning mode, but running it inside Projects and the list of first universities are 2025 launch details, and the help page for university students (A6) does not mention the mode.
- **Bears on:** Anthropic's own model for a school setup is one Project per assignment or topic, with a tutor-style mode on. (helper's inference)

#### A4. Anthropic names a Learning mode, but no help article found says how to turn it on
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, learning-with-ai

- **What it says:** Claude 101 lists learning new things as a strength and calls Learning mode "a new Claude experience" that guides your reasoning instead of giving answers. That sentence repeats the April 2025 Claude for Education post almost word for word, so it isn't new news. The 2026 Public Benefit Report lists Learning mode under user wellbeing, as a feature that helps people keep their thinking skills. Neither page says who has it or how to turn it on.
- **Source:** "What is Claude?" (Claude 101), https://academy.claude.com/courses/claude-101/what-is-claude (undated); "Anthropic 2026 Public Benefit Report", https://www-cdn.anthropic.com/a9ceec76a54d28d27affffcdab6faf7c142cd587.pdf (undated; mentions September 2026 events). Read 9 November 2026.
- **Kind:** Academy course lesson; report
- **Current?** Current, but no setup steps given. **28 December 2026:** Claude 101 has been rewritten and this lesson no longer mentions Learning mode; what still holds is that the Public Benefit Report names it and that help-centre searches today found no article on turning it on.
- **Bears on:** This helper's help-centre searches for "learning" and "styles" found no article on Learning mode or on choosing a style in Claude.ai. So you can't count on a switch; the dependable way is to describe the tutor behaviour yourself (see B3 and B8). (helper's inference)

#### A5. In Claude Code, the Learning and Explanatory styles turn it into a teacher
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, learning-with-ai

- **What it says:** A help article says Claude Code is "a powerful learning tool" when set up to explain, and tells you to turn on the Explanatory or Learning style in `/config`. Anthropic's Learning Output Style plugin for Claude Code stops at real decision points and asks you to write 5 to 10 lines of code yourself. You write the parts worth learning (algorithm choices, design patterns, data structures). Claude writes the boilerplate, sets up the file, and explains the trade-offs. Older findings on the Learning style are in `Working with the person.md` ("Learning-style collaboration").
- **Source:** "Claude Code power user tips", https://support.claude.com/en/articles/14554000-claude-code-power-user-tips (undated; the page says only that it was updated over a week ago); "Learning Output Style", https://claude.com/plugins/learning-output-style (undated). Read 9 November 2026.
- **Kind:** Support article; plugin page
- **Current?** Current. **28 December 2026:** The Learning style is built into Claude Code, so the separate plugin is not needed to get it (`Claude Code and coding projects.md`, A8).
- **Bears on:** For a coding project you also want to learn from, such as a first app, turn the style on at the start. (helper's inference)

#### A6. Anthropic's help page for university students lists study uses and draws one line: not for work you're expected to do alone
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: education, learning-with-ai, claude-app
- **What it says:** For students whose university provides Claude. Listed uses include finding gaps in a literature review, feedback on drafts, help with citations, practice questions, study guides and flashcards, simpler explanations, step-by-step explanations of problems, and study schedules. It says to follow the university's academic integrity rules, and that Claude should not complete assignments you are expected to do independently. The university may have changed features or set its own policies.
- **Source:** Use Claude for Education at your university, https://support.claude.com/en/articles/11139144-use-claude-for-education-at-your-university, "What can I use Claude for as a student?" (dated 10 November 2026). Read in full.
- **Kind:** documented. Anthropic help article; it gives no evidence on what helps learning.
- **Current?** Yes. It is the plainest rule Anthropic gives students. It covers university accounts only and says nothing about Learning mode or school pupils (A1, A2).
- **Bears on:** "Feedback on drafts" and "step-by-step explanations" can still replace your own thinking, so B4's three questions apply to the allowed uses too. (helper's inference)
- **Find on page:** "should not be used to complete assignments"

### B. Learning versus outsourcing (AI Fluency for students)

#### B1. Using AI to do the work is different from using it to learn, and the cost shows up later
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai

- **What it says:** The student course separates letting AI do your work from using AI to do your work better and to learn. If you regularly let AI think for you, you skip building critical thinking, and it shows in an exam without AI, in an interview where you must explain your thinking, or at work when you can't tell good AI advice from bad. The course calls the learning route harder but the one that builds real skill, and it frames fluency as augmentation (adding to your work), not automation (AI doing it).
- **Source:** "AI as a learning partner", https://academy.claude.com/courses/ai-fluency-for-students/ai-as-a-learning-partner; "AI Fluency Framework", https://academy.claude.com/courses/ai-fluency-for-students/ai-fluency-framework; "Welcome to AI Fluency for students", https://academy.claude.com/courses/ai-fluency-for-students/welcome-to-ai-fluency-for-students. Undated; read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current course; it names no model and says it teaches lasting principles, not tool tips. **28 December 2026:** The lesson was opened with its transcript and every exercise tab, which a plain page read misses; it still says this, and later evidence on people points the same way (D3, D8).
- **Find on page:** "genuine learning with AI takes more effort"; "augmentation (adding to your work)"
- **Bears on:** Before any school task, decide which part you are meant to learn. That part stays yours.

#### B2. Start from the learning goal, then decide what Claude does
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai, delegation

- **What it says:** Before opening Claude, ask what the work is meant to teach you. If the goal is better argumentative writing, don't have AI write the arguments. Have it act as a debate partner that throws counterarguments at you while you build your own position. The course also says to choose a tool built for learning where you can ("platform awareness"), because many assistants default to handing over answers.
- **Source:** "AI as a learning partner" (URL above), section on Delegation. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** The transcript still says this, debate-partner example included.
- **Find on page:** "what you're trying to learn and choosing AI systems designed for education"
- **Bears on:** The first line of a study chat should name the goal (for example, that you are trying to get better at a skill), not just the task. (helper's inference)

#### B3. Tell Claude to coach you, and ask for kinds of help that make you think
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai, prompting

- **What it says:** Most assistants try to be helpful by giving direct answers, so for learning you must say what help you want. Name a role (tutor, professor), a way of behaving (only ask me questions), and a format (worksheet, list, a table that updates as you go). The course gives sample openers (sample text, not the page's own advice): one asks Claude to question you instead of explaining photosynthesis, one asks for a pointer and easy practice problems without solving a logarithm problem, and one asks for questions that deepen your own reading of a poem. Other good requests: hints, comprehension questions, criticism from another point of view, re-explanation with new examples, practice problems that build on homework, and asking Claude to act as your student so that you teach it. In the course's words: "We're asking AI to be a coach, not a substitute player."
- **Source:** "AI as a learning partner" (URL above), section on Description. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** The quoted line is in the video transcript, which has to be opened by hand; note that a similar instruction did not always hold in one course, where a student kept pressing a tutor chatbot for the solution (D8).
- **Bears on:** These go in a project's standing instructions for any study Project. Exact wording is covered in "Prompting.md".

#### B4. A three-question check: am I learning, or just along for the ride?
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai

- **What it says:** Ask yourself: can I explain this to someone else? Could I solve a similar problem without AI? Do I understand why it works, not only that it works? If you have been asking questions and working through problems with Claude, the answers are more likely yes. Feeling stuck and frustrated is described as your brain building new connections.
- **Source:** "AI as a learning partner" (URL above), section on Discernment. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** The three questions are still in the lesson transcript, and they do not depend on any model.
- **Find on page:** "whether you're truly learning or just along for the ride"
- **Bears on:** It works as an end-of-session check in any learning project. (helper's inference)

#### B5. Check important facts against sources that aren't AI
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai, accuracy

- **What it says:** Judging Claude's accuracy is hardest when you are new to a topic. You stay responsible for what you learn from it, so check important knowledge against sources that are not AI, the same way you would check anything on the internet.
- **Source:** "AI as a learning partner" (URL above), section on Discernment. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. D4 has newer evidence that agrees. **28 December 2026:** Still true. The video transcript at https://academy.claude.com/courses/ai-fluency-for-students/ai-as-a-learning-partner says to verify important knowledge from AI "by using other non-AI sources", and the September 2026 interviews agree (D4). It is only behind the Transcript button, not in the summary, so there are no "Find on page" words the script could find.
- **Bears on:** In a school project, each key fact should be checked against at least one source that isn't AI. (helper's inference from the page's advice to verify important knowledge with non-AI sources.) More on sources is in `Accuracy, invention and sources.md`.

#### B6. Diligence for students: follow school policy, be open about AI use, and be able to explain every part
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai, ai-fluency, education

- **What it says:** The course splits diligence into three parts. (1) Creation: use the AI tools your school allows and follow its policies. If you wonder why a rule exists, ask the AI about the learning science behind it. (2) Transparency: be open about how you used AI, follow any disclosure rule you've agreed to, and keep a record even when none is required, because documenting it is a skill too. (3) Deployment: when you hand work in, you should be able to explain every part, stand by it, and apply it to new cases. If someone asks why you took an approach and the honest answer is that AI chose it, you haven't learned it.
- **Source:** "AI as a learning partner" (URL above), section on Diligence; "AI Fluency Framework" (URL above). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** Still in the lesson transcript, and Anthropic's help page for university students now sets the same limit (A6).
- **Find on page:** "following academic policies while maintaining the ability to explain"
- **Bears on:** Before you hand anything in: is AI use allowed for this task, is it disclosed as required, and can you defend every choice in it yourself?

#### B7. Write a "learning context document" once and reuse it
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai, context

- **What it says:** The first exercise has you reflect offline (courses, strong and weak subjects, how you learn, worries about AI, boundaries), then talk it through with Claude and have Claude turn it into a document. The document includes a "How I Want to Work with AI" section and your school's AI policy. You paste it at the start of future study chats. The course warns you to protect your own and others' privacy in what you share.
- **Source:** "AI Fluency Framework" (URL above), exercises. Read 9 November 2026.
- **Kind:** Academy course lesson (exercise)
- **Current?** Current. **28 December 2026:** The "How I Want to Work with AI" section is still there, in the third exercise tab.
- **Bears on:** This is the student version of a project's standing context file. It fits as Project instructions or a file at the top of a project folder. See "Files, memory and organization" research for where to keep it. (helper's inference)

#### B8. Set Claude up as a study buddy with a plan for each kind of task, then test it
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai, prompting, instructions

- **What it says:** The exercise sets Claude up for ongoing use. It should first find out what you're trying to learn, ask questions instead of giving answers, check your understanding before moving on, give practice problems, and link to earlier learning. It suggests a plan per task: hints only for problem-solving; questions that get harder for concept review; quizzes that explain why wrong answers are wrong for exam prep; help building your own argument for writing; restating in your own words for reading; and checking that you understand the assignment brief. Then try it on real coursework, see whether it keeps tutoring or slips into giving answers, adjust, and save the instructions.
- **Source:** "AI as a learning partner" (URL above), exercise "Configuring your AI learning partner". Read 9 November 2026.
- **Kind:** Academy course lesson (exercise)
- **Current?** Current. **28 December 2026:** The exercise is unchanged, and its last step, testing whether Claude slips into giving answers, is worth doing (D8).
- **Find on page:** "slips into just giving answers"
- **Bears on:** These plans make good reusable Project instructions or a skill. The step of testing whether it slips is a small eval, covered in `Testing changes (evals).md`. (helper's inference)

#### B9. Keep a weekly learning journal in one ongoing chat
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai, memory

- **What it says:** Start a separate chat to use as a journal. Each week, note what you worked on, what clicked and what is still fuzzy, how AI helped you learn (not just finish), which study strategies worked, what to review, and one skill gained. Mark where AI helped and where you worked alone, record breakthroughs, write a monthly summary, and reread entries before exams.
- **Source:** "AI as a learning partner" (URL above), exercise "Creating your living learning journal". Read 9 November 2026.
- **Kind:** Academy course lesson (exercise)
- **Current?** Current. **28 December 2026:** The journal exercise is unchanged, in the second exercise tab.
- **Find on page:** "a living learning journal that tracks your growth"
- **Bears on:** A long-running chat fills up. Keeping the journal in a file Claude rereads may hold up better. See `Long chats and context.md`. (helper's inference)

#### B10. Write your own AI policy: where you will and won't use AI, how you'll disclose it, and what you'll practise without it
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai, ai-fluency

- **What it says:** The last lesson has you write a personal AI collaboration policy and revisit it. Before drafting, you list your "red lines" (situations where you absolutely won't use AI). Its suggested sections: when you will and won't use AI (including situations where you'll work on your own, such as exams, showing mastery and original thinking); how you'll use it to learn; disclosure rules; skill upkeep (regular AI-free work, signs you lean on AI too much and signs you use it too little); ethics (fact-checking, respect for others' work, privacy); and growth. Keep it short enough to use, date it, plan updates, and test it on real cases (an assignment, a job application, a small project). "Being the human in the loop" means you decide what to ask, judge whether the answer makes sense, and decide whether it is good enough to use.
- **Source:** "Being the human in the loop", https://academy.claude.com/courses/ai-fluency-for-students/being-the-human-in-the-loop (undated). Read 9 November 2026.
- **Kind:** Academy course lesson (exercise)
- **Current?** Current. **28 December 2026:** All three exercise tabs were opened and still match; the monthly recap (B13) is a rough way to compare the policy with what you did.
- **Bears on:** A one-page policy at the top of a project folder can be read by every chat. Unlike system rules, it is the person's own commitments. (helper's inference)

#### B11. Applications and career materials: Claude researches and coaches, and every claim must be yours
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: jobs, learning-with-ai

- **What it says:** The career lesson says recruiters spot generic AI-written résumés and cover letters. Claude is good for researching roles and fields, for asking you questions to draw out your goals and values, for coaching skills, and for mock interviews. It "can even write drafts that you take bits and pieces from", but you are responsible for presenting yourself. The résumé exercise: Claude critiques against a real job description and makes a to-do list. Then it asks you for real experiences, and you revise so every point is backed by a real example. For mock interviews, tell Claude to ask one question at a time, wait for your answer, and ask at most one follow-up. Don't memorize scripts.
- **Source:** "AI in career planning", https://academy.claude.com/courses/ai-fluency-for-students/ai-in-career-planning (undated). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** The 17 November doubt is settled: the drafts line is in the video transcript, and the mock-interview instructions (one question at a time, at most one follow-up) are in the third exercise tab.
- **Bears on:** Anthropic's hiring guidance (draft first yourself) is in `Working with the person.md`. This lesson is looser: drafts you take pieces from. Both agree the experiences must be real. See "Where sources disagree".
- **Re-checked 17 November 2026 (built-in browser page text):** the lesson page's text now shows the interview point only as a learning objective, "Practice interview skills with AI as your coach", and a takeaway, "AI excels at research, brainstorming, and practice but you must drive the strategy". The words "one question at a time" and "mock interview" are not in the page text read; the mock-interview detail above may sit in the lesson's video or exercise, which were not opened. The text above is what was read on 9 November 2026.

#### B12. A career plan built from your résumé and target roles: a forward plan plus a record of evidence (added after first check)
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: jobs, claude-app, connectors

- **What it says:** A sample prompt (sample text) from a second-year student names three target roles and asks Claude to compare the résumé against them. It asks for two documents. The first is a forward-looking action tracker: skill gaps with projects to build, a semester-by-semester timeline, people to contact, and a learning roadmap. The second is a backward-looking evidence bank: finished projects with numbers, skills with proof, achievements, and STAR interview stories tagged by skill. Follow-ups: prepare for a coffee chat with someone in the field; have Claude teach you how to adapt materials for different roles; update the plan when goals change. Tips:
  - Use the Anthropic Economic Index to see whether people in that job mostly use AI as a thinking partner or hand whole tasks to it.
  - Make a custom style so Claude acts like a career counsellor: it asks clarifying questions when you have doubts and helps weigh trade-offs when you propose ideas.
  - Upload the résumé, tracker and log once to a Project's knowledge so every chat in it can use them. Claude's Memory can learn your priorities from the conversations in that Project.
  - Use web search for quick facts and Research for deeper reports.

  The example connects the résumé through the Google Drive integration. The page says this gives Claude the résumé as a working document that stays current, rather than a static uploaded PDF.
- **Source:** "Plan your career path", https://academy.claude.com/use-cases/plan-your-career-path (undated; the sample plan runs from 2025 to 2027). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** The page is live; its sample plan is dated 2025. **28 December 2026:** The plan and the evidence log still hold, but the tip to make a custom style is gone: the page now says to put the career-counsellor behaviour in the instructions of a Project.
- **Find on page:** "Backward-looking evidence bank showing"; "ask Claude to respond like a career counselor"
- **Bears on:** The pairing of a forward plan with an evidence log suits any long project: one file for what to do next, one for what has been done and what proves it. Every entry in an evidence log has to come from what actually happened (see B11). The page prefers Google Drive so the résumé stays current; anyone who keeps Google separate from Claude can upload the file again when it changes. (helper's inference) For making the documents themselves, see "Making things and creative work.md".

#### B13. Claude's monthly recap estimates what you used it for, which you can compare with your own rules
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, memory, ai-fluency, learning-with-ai
- **What it says:** Under Settings, then Wellbeing, then Reflect, Claude sums up your last full month (or the past 3, 6 or 12): topics with percentages, when you use it, habits that work, and often one or two things to try. Its observations draw on four skills: what to hand off, giving context, weighing what comes back, and being open about AI use. It needs memory turned on and is still being rolled out to Free, Pro, Max and Ultra plans; Team and Enterprise plans don't have it. It is designed to leave out incognito chats, chats that use health or personal finance connections, and work that ran only on your computer. Anthropic says the percentages and summary can be inaccurate.
- **Source:** See your monthly recap, https://support.claude.com/en/articles/15672559-see-your-monthly-recap, "Open your recap", "What your recap shows", "What’s included in your recap", "Why does a percentage or stat look off?". Read in full.
- **Kind:** documented. Anthropic help article; no evidence that it changes habits.
- **Current?** Yes; the help centre lists it as updated on 10 December 2026.
- **Bears on:** A monthly check on the personal policy in B10 and the journal in B9: which subjects did you bring, and do they match your rules? It gives topics, not a count of answers against practice, so judge that part yourself. (helper's inference)
- **Find on page:** "the topics you spent time on"

### C. Telling people how you used AI (the AI diligence statement)

#### C1. An AI diligence statement says what AI did, what you did, how you checked it, and who is responsible
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, learning-with-ai

- **What it says:** It works like the methods section of a science report, for your AI use. Five parts: (1) what AI helped with, named specifically (drafting, research synthesis, data analysis, editing, formatting), never a vague line that AI contributed; (2) which tool, by name (Claude, not just an AI assistant); (3) how you steered it and how you checked it (against primary sources, statistics cross-checked, a peer review); (4) what you changed, where your own judgment shows; (5) that you stand behind the final work. The page's own example statement names Claude's role (synthesis, voice, tone, format) and takes full responsibility.
- **Source:** "Writing an AI diligence statement", https://academy.claude.com/tutorials/writing-an-ai-diligence-statement, sections "What is an AI diligence statement?" and "Five elements to include". Undated; read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current; no model named. Written for professionals; the teacher courses use it for students (E1).
- **Find on page:** "they make clear who is accountable for the final product"
- **Bears on:** If a school asks for disclosure, this is a ready structure. Keeping a running log during the project makes it easy to write. (helper's inference)

#### C2. Draft it with Claude in four steps, and check the statement itself is true
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, learning-with-ai, accuracy

- **What it says:** (1) Describe the project and exactly how you used AI. The page's sample prompt (sample text) names the corrections the writer made. (2) Check the draft and add missing checks. (3) Make longer and shorter versions for different readers. (4) Check the statement is accurate: if it says you checked all citations, make sure you did. "Your AI diligence statement is itself a claim about your process."
- **Source:** Same page, steps 1 to 4. Read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current. **28 December 2026:** The four steps and the quoted line are still on the page, and nothing in them depends on a model.
- **Bears on:** Claude may write a disclosure that claims more checking than you did. The record of what you did has to come from you. (helper's inference)

#### C3. Reuse the structure, never a generic statement; vague or missing disclosure erodes trust
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, learning-with-ai, accuracy

- **What it says:** The FAQ: a template you fill in per project is fine, but a copied generic statement is worth little. A specific statement makes work look more credible, not less, in most cases. Trust erodes when disclosure is vague or missing, especially if AI use is found later. If there is no policy, start writing statements anyway. You decide how much you stand behind each piece and can tell readers how to read it (the page's example says Claude made a summary and asks readers to read it with discernment). To trust AI output, scale your checking to the stakes, ask for sources and check them, ask the same question different ways, and ask for direct quotes from documents instead of paraphrase.
- **Source:** Same page, "Frequently asked questions". Read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current. **28 December 2026:** The FAQ still says all of this; it was written for professionals, so for graded work B6 is stricter.
- **Find on page:** "Vague or absent disclosure is what erodes trust"
- **Bears on:** In school, the freedom to decide how much you stand behind is limited by B6: graded work must be fully yours to explain. (helper's inference)

### D. Research on students, learning and checking (Anthropic's, plus one outside trial)

#### D1. University students (2025): about half of conversations asked for answers or content directly; Claude did mostly higher-order work
- **Track:** status: history | by: Anthropic (Kunal Handa and others) | from: anthropic | published: 2025-04-08 | checked: 2026-12-28 | shelf: never | about: education, learning-with-ai

- **What it says:** This is already in `Working with the person.md` ("Older: students' direct versus collaborative use"). New detail: after filtering, 574,740 academic conversations over 18 days. The four styles each took 23% to 29%, and "nearly half (~47%)" were Direct. Integrity examples included answers to multiple-choice questions and rewording text to dodge plagiarism checks. The report says whether a chat counts as cheating depends on context and course policy, which the data can't show. Even collaborative homework help can offload a lot of thinking.
- **Source:** "Anthropic Education Report: How University Students Use Claude", https://www.anthropic.com/research/anthropic-education-report-how-university-students-use-claude (8 April 2025; metadata modified 23 October 2026). Read 9 November 2026.
- **Kind:** Research
- **Current?** Claude 3.x era. D3 and D4 are newer. **28 December 2026:** A record of how early adopters at universities used Claude in spring 2025, not a picture of students now.
- **Bears on:** Background. Whether a use is allowed is decided by the course, not by the tool.

#### D2. Professors (2025): a thought partner, not a substitute; build basic skills without AI so you can judge AI
- **Track:** status: partly | by: Anthropic (Drew Bent and others) | from: anthropic | published: 2025-08-27 | checked: 2026-12-28 | shelf: 365d | about: education, learning-with-ai

- **What it says:** From about 74,000 higher-education conversations plus 22 Northeastern faculty. Teachers worry about cheating and "cognitive offloading" (handing your thinking to AI). Some are redesigning work so it can't be done by AI, and one says they will never again assign a traditional research paper. A professor's advice: "Use it as a thought partner, not a thought substitute." The report says students still need to build basic skills without AI so they can judge what it produces, and that checking AI output is becoming a key skill. Faculty rated grading as where AI works least well, and most think grading shouldn't be close to fully automated.
- **Source:** "Education Report: How educators use Claude", https://www.anthropic.com/research/anthropic-education-report-how-educators-use-claude (27 August 2025). Read 9 November 2026.
- **Kind:** Research
- **Current?** 2025; university only, early adopters. **28 December 2026:** The advice still holds; the figures and the professors' view that AI grades badly come from spring and summer 2025 and were not repeated on newer models.
- **Bears on:** Expect assignments built to resist AI or to grade process (see E1). (helper's inference) The report says some basic skills are meant to be built without AI.

#### D3. A randomized trial: people who learned a new coding library with AI help scored 17 points lower on understanding; how they used AI made the difference
- **Track:** status: current | by: Anthropic (Judy Hanwen Shen, Alex Tamkin) | from: anthropic | published: 2026-01-29 | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai, coding-agents

- **What it says:** 52 mostly junior engineers learned an unfamiliar Python library (Trio). The AI group finished about 2 minutes faster (not significant) but averaged 50% on the quiz against 67% for hand-coders, with the biggest gap in debugging. Low scorers (under 40%) handed all the code to AI, slid into handing it over, or used AI to debug instead of to understand. High scorers (65% or more) asked follow-up questions after generating code, asked for code with explanations, or asked only conceptual questions and fixed their own errors (and were second fastest). The authors: "Cognitive effort—and even getting painfully stuck—is likely important for fostering mastery." Limits: small sample, a quiz right after the task, no long-term test, and patterns show association, not cause.
- **Source:** "How AI assistance impacts the formation of coding skills", https://www.anthropic.com/research/AI-assistance-coding-skills (29 January 2026; modified 20 October 2026). Read 9 November 2026.
- **Kind:** Research
- **Current?** 2026. The setup differs from agentic tools like Claude Code, and the authors expect such tools to affect skill development even more. **28 December 2026:** Nothing found overturns it, and a course-long trial in mathematics points the same way (D8), though the links between ways of using AI and scores rest on groups of only two to seven people.
- **Bears on:** The strongest first-party evidence that how you use Claude decides whether you learn. Asking concepts and fixing your own errors is the pattern to copy in a coding or math project. (helper's inference)

#### D4. How people check Claude's work (2026): most check against something outside the chat; not knowing the subject is the biggest barrier
- **Track:** status: current | by: Anthropic (Kristen Swanson and others) | from: anthropic | published: 2026-09-10 | checked: 2026-12-28 | shelf: 365d | about: accuracy, ai-fluency, learning-with-ai

- **What it says:** Interviews with 129 Academy learners (mostly daily users). 51% checked Claude against something external (source documents, official docs, their own data, a person, or another AI). A plain read-through was the minority practice. The top named barrier was lack of subject expertise (14 of 62 who named one), above time pressure. Half of those who described a missed error changed how they work: they had Claude quote its source first, checked at each step instead of only at the end, or used one agent to make and others to check. Five suggested tools: make a check (like a software test) for your common work (a rubric, for writing); a published discernment-nudge skill; Claude Code's built-in adversarial review, which starts a fresh subagent to check the work; a list of people to ask; and asking Claude to quote and link the source for each claim, marking anything from general knowledge "unsourced" (sample prompt text on the page).
- **Source:** "Anthropic Education Report: How people check Claude's work", https://academy.claude.com/tutorials/discernment-toolkit (citation date 10 September 2026). Read 9 November 2026.
- **Kind:** Research (Academy)
- **Current?** September 2026. Self-selected, experienced sample; self-report; no claims about how common these are. **28 December 2026:** The page still says all of this, and it is the newest Anthropic study of checking found.
- **Find on page:** "51% of the participants we interviewed described verifying"
- **Bears on:** Students are almost always outside their expertise, which is exactly the hard case. Building a rubric-based check, or asking for "unsourced" labels, helps in any school project. (helper's inference)

#### D5. Checking skills don't grow just from using Claude more; they have to be taught
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, accuracy

- **What it says:** Across over 50,000 conversations, Description skills appear to grow naturally with time and use, but Discernment (judging Claude's output) does not grow with tenure and must be taught. In Chat, the key habit is iterating: people who send one message and leave show almost no critical evaluation. Each lesson should end with a "now question it" step. More is in "AI Fluency.md".
- **Source:** "Getting good at Claude: A research-backed curriculum", https://academy.claude.com/tutorials/getting-good-at-claude-a-research-backed-curriculum (undated; post-dates the February 2026 AI Fluency Index). Read 9 November 2026.
- **Kind:** Research-based Academy tutorial
- **Current?** 2026. **28 December 2026:** The page still says that judging output does not grow with time and has to be taught; it gives no figures for this.
- **Find on page:** "It doesn't grow with tenure"
- **Bears on:** A student can't count on getting better at catching Claude's mistakes just by using it. It needs a deliberate checking step. (helper's inference)

#### D6. Anthropic's own standard is to help people learn while still thinking for themselves, and it says it lacks evidence yet
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: education, learning-with-ai

- **What it says:** The Public Benefit Report lists the standard "Help people learn more, faster, while still thinking for themselves." It reports reach (Claude for Teachers, teachers in Ghana and in 63 countries via Teach For All) but no learning results, and says Anthropic does not yet have evidence its education efforts work and hasn't collected enough data.
- **Source:** "Anthropic 2026 Public Benefit Report", https://www-cdn.anthropic.com/a9ceec76a54d28d27affffcdab6faf7c142cd587.pdf (undated; on or after September 2026). Read 9 November 2026.
- **Kind:** Report
- **Current?** 2026. **28 December 2026:** The report still says it has no evidence yet that this work has had its intended effects, and no later results were found.
- **Bears on:** First-party advice on learning with Claude is mostly principle and practice, with little measured outcome; D3 is the main exception. (helper's inference)

#### D7. Anthropic's teaching principles: keep practising what matters to you, check in proportion to the stakes, learning takes effort
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-08-20 | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, learning-with-ai

- **What it says:** The article introducing Claude Academy says AI instruction should increase people's agency and help them expand what they can do. It encourages people to keep practising skills that matter to them so the skills don't fade. It teaches lasting habits like "verify in proportion to the stakes" instead of prompt tricks. It covers the whole workflow, including what to delegate and how to disclose, and gives the example of drafting a memo's sensitive parts yourself while leaving summary slides to AI. Once you use AI well, it can support learning on any topic through diagrams or Socratic discussion.
- **Source:** "Anthropic's approach to teaching and learning AI", https://claude.com/resources/articles/anthropics-approach-to-teaching-and-learning-ai (20 August 2026). Read 9 November 2026 (noted, not used, in the 31 October research).
- **Kind:** Article (claude.com resources)
- **Current?** August 2026. **28 December 2026:** The article is unchanged, and its principles do not depend on a model.
- **Bears on:** Same principle as B10: decide which skills you keep practising yourself.

#### D8. Outside: in a university proof course, early access to AI tools raised homework scores but brought no detectable exam gain
- **Track:** status: current | by: Carnegie Mellon University (Eason Chen, Ken Koedinger and others) | from: expert | published: 2026-10-22 | checked: 2026-12-28 | shelf: 365d | about: education, learning-with-ai, math
- **What it says:** 153 students in a course on mathematical proof were randomly given two AI tools earlier or later. Those with early access scored 2.56 points higher on homework (likely range 0.17 to 4.94), but the groups did not differ significantly on the next exam, taken without AI. Later, when everyone had access, each extra 100 messages to the open chatbot went with a score about 3 points lower on the following exam, after allowing for earlier exam score and confidence. The other tool commented only on a proof the student had already written, and its use showed no such link. The chatbot had been told to give hints and not full answers, but students could press it for more. The authors advise against using an open chatbot as a tutor.
- **Source:** Supporting or Replacing Students' Reasoning? Cognitive Offloading in AI-Assisted Proof Learning, https://arxiv.org/abs/2610.31481; details from https://arxiv.org/html/2610.31481v1, sections on design, results and limitations. Read in part.
- **Kind:** measured. Preprint by the team that ran the tools, in one course, on OpenAI models from 2024.
- **Current?** Yes, as evidence about students, not about Claude. Only the homework and first exam comparison was randomized, and it tested both tools together, so it can't say which one is better. Students chose how much to use the chatbot, and less confident students used it more; the authors adjusted for that, but other differences could remain. Other trials of AI tutors range from gains to losses, and making students try first has not reliably helped (`Education and learning.md`, D1 and D4).
- **Bears on:** Write your own attempt first, then ask Claude to say where it goes wrong. An instruction to give only hints (B3, B8) may not hold if you keep pushing for the answer. (helper's inference)
- **Find on page:** "did not translate into detectable gains"

### E. What teachers are told, read from the student's side

#### E1. Teachers may grade the process, not only the product: chat logs, a diligence statement and a learning journal
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: education, ai-fluency

- **What it says:** The Teaching AI Fluency course suggests three kinds of assessment: outcome (what was produced), process (how the student worked with AI, from annotated chat logs), and reflection (what the student learned about their own approach). Its worked example: an essay on generative AI's impact, handed in with the essay, a link to the AI chat, a diligence statement and a learning journal. The teacher checks for clear human oversight, whether the student built shared context, whether prompting improved, and whether the student corrected course after errors. For discernment, teachers can ask for a decision log of which AI output was kept, changed or thrown out.
- **Source:** "How do we assess the 4Ds?", https://academy.claude.com/courses/teaching-ai-fluency/how-do-we-assess-the-4ds (undated). Read 9 November 2026.
- **Kind:** Academy course lesson (for teachers)
- **Current?** Current. **28 December 2026:** The transcript still lists the three kinds of assessment and the decision log; whether a given teacher does this depends on the school.
- **Find on page:** "process-based (examining how students work with AI over time)"
- **Bears on:** Keep chat links, a log of kept, changed and rejected output, and the diligence notes as you go. They may be asked for, and they are hard to rebuild afterwards. (helper's inference)

#### E2. Assignment types a student may meet, which are also good self-practice
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: education, ai-fluency

- **What it says:** Teachers are offered: improve a mediocre AI output; run the same task through several AI tools or modes and compare; meet tight limits (format, length, audience) and hand in the prompts used; peer review against your own stated goals; annotated chat logs; narrated screen recordings; a personal "process playbook" of what works for which tasks; an AI or peer debrief of a chat log; learning journals; and, if only one, a personal policy statement. Teachers are told to make clear they grade the collaboration process and reflection, not only the output.
- **Source:** "Designing assignments for AI Fluency", https://academy.claude.com/courses/teaching-ai-fluency/designing-assignments-for-ai-fluency (undated). Read 9 November 2026.
- **Kind:** Academy course lesson (for teachers)
- **Current?** Current. **28 December 2026:** The lesson still offers these assignment types, process playbook included.
- **Find on page:** "learning journals and personal policy statements"
- **Bears on:** A "process playbook" (what works for research, for writing, for problem-solving) is a useful file in any long-running project. (helper's inference)

#### E3. Decide the split before starting: Claude helps gather and organize, and the conclusions stay yours
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: education, delegation

- **What it says:** The teacher lesson's example: a student writing a policy brief on digital privacy lets AI help with the research synthesis but keeps the policy recommendations for themselves. That choice raises questions: what data can be shared with the tool, how to credit AI, and how to fact-check. It also runs the other way: a student who must represent people's voices accurately lets AI find patterns in interviews but keeps interpretation. The lesson's exercise also starts from a constraint: if the school requires all AI use to be clearly labelled, how does that change the way the student splits the work? Students who do this well can explain why their approach fits their goals and values.
- **Source:** "The Delegation-Diligence loop", https://academy.claude.com/courses/teaching-ai-fluency/the-delegation-diligence-loop (undated). Read 9 November 2026.
- **Kind:** Academy course lesson (for teachers)
- **Current?** Current. **28 December 2026:** Still true. The policy-brief example, the interview example and the labelling exercise are all in the video transcript at https://academy.claude.com/courses/teaching-ai-fluency/the-delegation-diligence-loop, behind the Transcript button. The words below come from the page's takeaways and cover only the last sentence above.
- **Find on page:** "articulate why their approach aligns with goals and values"
- **Bears on:** A history or research paper fits this pattern well: Claude gathers and sorts, and the thesis and judgments are yours. (helper's inference)

#### E4. Work in conversations, not single prompts, and notice what carries over between chats
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: education, context

- **What it says:** Teachers are told to set work that needs many turns in one chat, and work across several chats so students learn what context carries over and what has to be given again. They should have students record how the collaboration changed. Healthy signs are shared shorthand with Claude and a more exploratory style over time. The sample role instructions (sample text) include asking Claude to be "a kind but rigorous skeptic", using analogies from a hobby, or holding criticism until you've explored first.
- **Source:** "The Description-Discernment loop", https://academy.claude.com/courses/teaching-ai-fluency/the-description-discernment-loop (undated). Read 9 November 2026.
- **Kind:** Academy course lesson (for teachers)
- **Current?** Current. **28 December 2026:** The quoted words are in the video transcript, along with the advice to work both in one long chat and across several.
- **Bears on:** What doesn't carry over between chats belongs in a file or Project instructions. See `Files, memory and organization.md`. (helper's inference)

#### E5. Decide in advance which work you'll always do yourself
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: education, ai-fluency

- **What it says:** The pK–12 teacher course has teachers write a short values document with intentions, principles (for example, review every output before your name goes on it, and say when AI helped with something significant) and boundaries. On boundaries: "What work do you want to do yourself because the doing is the point?" Deciding ahead makes the line easier to hold under pressure. Revisit it every few months.
- **Source:** "AI's constitution, pedagogy, and you", https://academy.claude.com/courses/ai-fluency-for-k-12-educators/ai-s-constitution-pedagogy-and-you (undated). Read 9 November 2026.
- **Kind:** Academy course lesson (for teachers)
- **Current?** Current. **28 December 2026:** The quoted question is in the video transcript, word for word, as is the advice to revisit the answer every few months.
- **Bears on:** The same question fits any learning project, such as the problem sets you work yourself or the essay you write yourself. (helper's inference)

#### E6. Tell Claude why a suggestion works or doesn't, and record what you rejected
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: education, ai-fluency

- **What it says:** The educators' course says don't just accept or reject AI suggestions. Explain why something fits or doesn't, which improves later suggestions. Record key decisions, which AI suggestions you rejected and why, and a short note on AI's role. One technique: ask Claude to act as one of your students and say where it would get confused. The course also says AI can complete many assignments well enough to pass, and there is no simple fix.
- **Source:** "Applying AI Fluency to course design and learning outcomes", https://academy.claude.com/courses/ai-fluency-for-educators/applying-ai-fluency-to-course-design-and-learning-outcomes; "Applying AI Fluency to learning materials and assignments", https://academy.claude.com/courses/ai-fluency-for-educators/applying-ai-fluency-to-learning-materials-and-assignments (both undated). Read 9 November 2026.
- **Kind:** Academy course lessons (for teachers)
- **Current?** Current. **28 December 2026:** Both lessons still say this, including that there is no simple answer to AI passing assignments.
- **Find on page:** "Note which AI suggestions you rejected and why"; "explaining why they work or don't for your specific students"
- **Bears on:** A student can flip the role play: ask Claude to act as the teacher or grader with the rubric and say where the work falls short. (helper's inference; not stated for students)

### F. Study tools: inline visuals and the Academy study walkthroughs

#### F1. Claude can draw an interactive visual inside its answer when a picture explains better
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, learning-with-ai

- **What it says:** When a visual is clearer, Claude builds one in the flow of the answer: a diagram, a chart, a simulation with sliders, a quiz, even sound. These are diagrams and tools, not generated images. It decides on its own, or you can ask for one in plain words, such as asking it to show or draw the idea. Buttons under a visual send follow-up questions and add a new visual below. You can ask it to redraw or to make a still diagram interactive. It works on web and desktop on all plans while in beta, not on mobile. Four suggested uses: watch a mechanism move, see a passage you can't picture, practise a concept, and work through your own notes or data.
- **Source:** "Visuals that appear as you study with Claude", https://academy.claude.com/tutorials/imagine-with-claude-student-guide (undated). Read 9 November 2026.
- **Kind:** Academy tutorial (written for students)
- **Current?** Current; beta. **28 December 2026:** Still a beta on web and desktop for all plans, not on phones; the help article on custom visuals adds that Opus does best at complex ones and that a visual is not saved unless you save it.
- **Find on page:** "Web and desktop, all plans while in beta"
- **Bears on:** Useful in physics, math and language study. (helper's inference) Save keepers as an artifact or image so they last beyond the chat.

#### F2. Treat a visual as unchecked: it was built for your question, not taken from a textbook
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, accuracy, learning-with-ai

- **What it says:** "It's built for your question, not pulled from a verified source", so a drawn visual can be wrong in ways a textbook figure rarely is. Spotting an error shows you understand. Being unsure shows where your grasp is weak. Save options: copy as image (for notes or slides), save as artifact (keeps it interactive), or download the code. Next steps: have Claude help write up what clicked, explain it to someone else, or map what you now understand and what is still fuzzy. Check the content against a real source before relying on it.
- **Source:** Same page, "What you can do with what Claude draws". Read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current. **28 December 2026:** The warning is unchanged; to keep the interactive version, ask Claude to turn the visual into an artifact.
- **Bears on:** Same check-against-a-source rule as B5, applied to diagrams.

#### F3. Interaction words get you something to work with; asking to explain gets a demo to watch
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, learning-with-ai, math

- **What it says:** In "Apply a formula as you learn it", a statistics student who can compute linear regression but has no feel for it asks for something to play with and drag around (sample prompt text). Claude gives a blank scatter plot to place and drag points on, with toggles for residuals and influence. Words about interacting (like "mess with", or asking to watch what happens) get a canvas you work on. A plain request to explain tends to get a ready-made demo. Follow-ups: ask for the math behind what you noticed, overlay a second method, or turn it into a test where you predict what an outlier will do before dragging it.
- **Source:** "Apply a formula as you learn it", https://academy.claude.com/use-cases/apply-a-formula-as-you-learn-it-in-chat-with-claude (undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current. **28 December 2026:** The page still says this and names no model.
- **Bears on:** Predicting first and then checking is the active kind of use that D3 links to better learning. (helper's inference)

#### F4. Say what you already understand so Claude builds the visual around the gap
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, learning-with-ai, physics

- **What it says:** In "Visualize the mechanism", a student knows a planet speeds up near the sun but not why. One line saying what you already know tells Claude what to skip, so the visual focuses on the unclear part. Claude builds three linked views on one slider. Follow-ups: click a button for a narrower question, redraw with one thing changed (for example, a comet's orbit), or "Quiz me on what this animation shows" (sample text).
- **Source:** "Visualize the mechanism behind an explanation mid-chat", https://academy.claude.com/use-cases/visualize-the-mechanism-behind-an-explanation-mid-chat (undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current. **28 December 2026:** The page still says this and names no model.
- **Bears on:** Each study request should start by saying what you understand and exactly what you don't get. (helper's inference)

#### F5. Ask Claude to find your misconception first, then teach from it, and set a test for understanding
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, learning-with-ai, effort

- **What it says:** Written for Opus 5.5. Claude asks diagnostic questions until it finds where your reasoning breaks (in the example, base rates in Bayesian reasoning). Then it builds a lesson around that gap, a workbook on your own data, and a concept map of related ideas. The sample prompt sets a success test: an explanation the learner could redo "with different numbers on my own" (sample text). Tips: describe your starting point clearly. Saying exactly which part you follow and which part loses you works better than saying you don't understand the whole subject. Opus 5.5 is said to keep instructions without reminders. Before acting on a generated workbook, recount one figure from the raw data by hand.
- **Source:** "Map your understanding and build lessons from the gaps", https://academy.claude.com/use-cases/map-your-understanding-and-build-lessons-from-the-gaps (undated; names Opus 5.5). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current for Opus 5.5. In November one line still named an older model. **28 December 2026:** The method is unchanged, but the page no longer names Opus 5.5: it says to pick the latest Opus (5.6 today) and a higher effort level, and the leftover line about an older model is gone.
- **Bears on:** A strong pattern for any subject: diagnose, then teach, then spot-check. (helper's inference)

#### F6. Upload your own data to explore it, but treat flagged patterns as leads, not conclusions
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: data, science, learning-with-ai

- **What it says:** Upload a CSV (the example is survey data on study habits and GPA) and ask Claude to point out anything surprising, so you get a reading along with the chart. A striking pattern may be real, a confound, or a quirk of the sample, and the chart makes all three look the same. Follow-ups: split by a third variable; have Claude write the report paragraph and flag where to hedge; or ask it to quiz you on the chart so it catches you reading cause into a confound (sample text).
- **Source:** "Chart your data in conversation with Claude before you commit to a reading", https://academy.claude.com/use-cases/chart-your-data-before-you-commit (undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current. **28 December 2026:** The page still says this and names no model.
- **Find on page:** "a confound, or a quirk of the sample"
- **Bears on:** Fits lab reports and science projects. (helper's inference) The page says you decide what holds up.

#### F7. Debate practice: read the strongest opposing case first, then practise against it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: artifacts, learning-with-ai

- **What it says:** Claude researches the strongest opposition and builds a practice tool (an artifact that calls Claude) that challenges you, scores your answers, and pushes harder when you dodge. Tip: ask for the research brief before the simulator so you understand the other side first. Ask for the best case against you, not a strawman. Follow-ups: for each weak point, why it was weak, what assumption failed, how an opponent would use it, and a stronger version. Also likely questions with 30-second answers, and practice against tactics like emotional stories.
- **Source:** "Debate practice with feedback", https://academy.claude.com/use-cases/debate-practice-with-feedback (undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current. **28 December 2026:** The page still says this; the first time the practice tool uses Claude, you are asked to allow it.
- **Find on page:** "Show me the research brief first, then create the simulator"
- **Bears on:** Matches B2: a debate partner, not someone who writes your arguments.

#### F8. Practice cases: you do the analysis, then Claude reviews it like a senior expert, kept in one Project
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, learning-with-ai

- **What it says:** For consulting-style cases: Claude pulls the case data into a spreadsheet and lists the questions to focus on. You do the analysis and write the recommendation, then Claude reviews it like a senior partner (numbers, logic, specific fixes). Follow-ups: show an equally strong alternative approach, or walk through a framework. Tips: practise different case types, keep all practice in one Project so you can compare and see progress (with Memory in Projects tracking where you struggle), and give Claude more thinking time for detailed reviews.
- **Source:** "Practice case interviews with feedback", https://academy.claude.com/use-cases/practice-case-interviews-with-feedback (undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current. **28 December 2026:** The page still says this; for more thinking it now points to Claude's thinking settings.
- **Find on page:** "Review it like a senior partner would"; "keep all your work there"
- **Bears on:** The order (Claude sets up, you do the thinking, Claude critiques) carries over to problem sets and practice exams. One Project per subject lets Claude track your weak spots. (helper's inference)

#### F9. Presentations: upload the rubric, say what you can't explain, and rehearse aloud
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, learning-with-ai

- **What it says:** For a group research presentation (sample: a 12-minute talk with 4 presenters), upload the paper, data and assignment rubric. Claude picks key findings, a story arc, slide outline and speaker notes, which you refine. Tips: start by telling Claude which parts of your own research you find hard to explain; practise aloud (voice mode) and ask whether your explanation is clear; prepare for questions and counter-arguments; and ask Claude to check for overlapping text and crowded slides.
- **Source:** "Turn research into presentations", https://academy.claude.com/use-cases/turn-research-into-presentations (undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current. **28 December 2026:** The page still asks for the assignment rubric and still starts from what you cannot explain.
- **Find on page:** "tell Claude which parts of your own research you find hard"
- **Bears on:** This is the only first-party walkthrough found that tells a student to give Claude the rubric. (helper's inference) It also suggests the Canva and Google Drive connectors.

#### F10. Turning notes into clean materials, and practice sets with the working left blank
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: math, education, learning-with-ai

- **What it says:** Written for a math professor: Claude turns photos of handwritten notes into a LaTeX document and PDF that looks like a textbook. One follow-up asks for a problem set where the setup is shown but the integration steps are left blank for the student. Use a Project to keep formatting the same across chapters.
- **Source:** "Create custom course materials", https://academy.claude.com/use-cases/create-custom-course-materials (undated). Read 9 November 2026.
- **Kind:** Academy use case (for teachers)
- **Current?** Current. **28 December 2026:** The page still offers the problem set with the working left blank.
- **Find on page:** "leave the actual integration steps blank for students"
- **Bears on:** A student can use the same request to leave the key steps blank for self-made practice from their own notes. (helper's inference)

#### F11. Side-by-side comparison tables from messy documents
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: data, business

- **What it says:** Written for comparing vendor proposals: upload documents in any format, say what matters, and Claude builds a comparison spreadsheet, flags hidden terms, and can draft a decision memo. Open the actual file, because the chat preview leaves out formatting.
- **Source:** "Compare and analyze competing options", https://academy.claude.com/use-cases/compare-and-analyze-competing-options (undated). Read 9 November 2026.
- **Kind:** Academy use case (business)
- **Current?** Current. **28 December 2026:** The page is unchanged and names no model.
- **Find on page:** "The chat preview shows basic structure, but the Excel file"
- **Bears on:** The same pattern works for comparing sources, programs or options in a school or personal project. The judgment stays yours. (helper's inference)

#### F12. Notes from message threads (low relevance)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors

- **What it says:** With desktop extensions on a Mac, Claude can read a Messages thread, research, and save organized notes to Apple Notes. The example is a potluck dessert plan. You choose which apps Claude can reach.
- **Source:** "Turn text threads to researched notes", https://academy.claude.com/use-cases/turn-text-threads-to-researched-notes (undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current. **28 December 2026:** The page still says this; both connections are desktop extensions for a Mac, not for a phone.
- **Find on page:** "extensions of Claude for Desktop on a Mac, not iPhone integrations"
- **Bears on:** Little to do with schoolwork. It shows that connectors can move notes between apps once you allow it.

#### F13. A custom study app (diagram explorer with quiz mode and flashcards): write the prompt like a design brief, then spot-check the facts (added after first check)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: artifacts, learning-with-ai, effort

- **What it says:** Claude can build an interactive study tool as an artifact. The example is an anatomy explorer (sample prompt text) that uses real diagrams from a published package, so Claude doesn't draw them itself. "Think of your prompt as a design brief": say what you're learning, how you want to interact, where the data comes from, and the look you want. You don't need all of that at first. Add technical fixes as you find what breaks, and mention problems you already know about up front to save rounds. Follow-ups add a quiz mode that tracks which body systems you get wrong, more detail, and a printable study guide plus Anki-style flashcards kept consistent with the app. Tips: paste errors into the chat. For complex apps, turn on Extended Thinking so Claude can plan first. The page says Opus 4.5 keeps your design decisions and technical context across long conversations, so long sessions build on earlier choices instead of drifting, and you can plan a long building session instead of specifying everything at once. It also says Opus 4.5's context window is large enough that you should paste whole textbook chapters or notes rather than a summary. The diagrams come from the package, but Claude writes the panel text, so check a few panels against your textbook or notes before studying from it, and ask Claude to fix anything that doesn't match.
- **Source:** "Build interactive diagram tools", https://academy.claude.com/use-cases/build-interactive-diagram-tools (undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Older: its tips name Opus 4.5. The point about long sessions may not hold the same way for current models; see `Long chats and context.md`. **28 December 2026:** The page has been updated: it no longer names Opus 4.5 and makes its points about long sessions and pasting whole chapters about Claude in general, and for complex apps it now says to raise the effort level, or turn on thinking if your model has that switch.
- **Bears on:** It partly answers when to stop iterating: keep going while each round builds on the last, and stop to check facts before you study from the result. (helper's inference) The page's closing line makes the split explicit: Claude builds the tool, and you do the learning. The fact check is the same rule as F2 and B5.

#### F14. Explaining a concept with a moving sketch: say where people get stuck, then predict before checking (added after first check)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: education, learning-with-ai

- **What it says:** Written for a professor planning a supply-and-demand lesson. You attach the sketch or slide you already use and say where students stall: they follow the crossing of the curves but not why the price goes there. Claude explains why the still picture loses people, offers a new framing, and draws an interactive graph with a price slider and a button that snaps the price to equilibrium. Follow-ups (sample prompts): add a step where the learner predicts which way the price moves, then checks, with the guess shown beside the result; click buttons for new scenarios; rebuild the same predict-then-check format for another concept. Tips: naming the exact misconception gets a focused visual. The predict-then-check interaction is Claude's guess at what would help, one way to build the graph that may not fit a given class, so try it on a few learners and tell Claude what happened so the next version is built around that. Finally, save it as an artifact to share, or create a skill from the visual so the same interaction can be reused for other concepts.
- **Source:** "Bring your whiteboard lesson to life", https://academy.claude.com/use-cases/bring-your-whiteboard-lesson-to-life (undated). Read 9 November 2026.
- **Kind:** Academy use case (for teachers)
- **Current?** Undated; uses the same inline-visuals feature as F1. **28 December 2026:** The page still says this; to reuse the format, it now says to ask Claude to rebuild it around another concept rather than to make a skill.
- **Find on page:** "students predict which way the price moves first"
- **Bears on:** A student can use it from the other side: attach your own notes or sketch, say the exact step you don't get, and ask for predict-then-check practice (as in F3 and F4). It also helps when you have to explain something to classmates or present it (F9). (helper's inference)

### G. Research, sources and literature reviews

#### G1. The Research feature: many searches, a cited report, and it can draw on connected accounts automatically
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: search, claude-app, connectors, opus-5.5, opus-4.8 | see: G9

- **What it says:** Research runs many searches that build on each other, plans first (with Thinking), and writes a report where each claim links to its source. It takes a few minutes or more. It is on paid plans (the help article lists Pro, Max, Ultra, Team and Enterprise) and needs web search on (turn it on with "+" then "Research"). Claude 101 adds that in the new Claude experience there is no web search toggle, because Claude searches when it helps. It runs on Opus 5.5, falling back to Opus 4.8, whatever model is chosen. It can use tools from your connectors (for example Gmail, Calendar, Google Docs) automatically, without asking for approval each time. On Team and Enterprise plans it won't work if an admin has turned off both Opus 5.5 and Opus 4.8. On mobile it searches the web only, and it can't use local MCP servers. It uses up limits faster than normal chat. If it doesn't kick in, say "please use the research tool to…".
- **Source:** "Use research on Claude", https://support.claude.com/en/articles/11088861-use-research-on-claude (undated; the page says only that it was updated over a week ago); "Research for deep dives" (Claude 101), https://academy.claude.com/courses/claude-101/research-mode-for-deep-dives (undated). Read 9 November 2026. The Academy tutorial "Using Research" (https://academy.claude.com/tutorials/using-research) was a 3-minute video with no page text then; its transcript is now shown (G9).
- **Kind:** Support article; Academy course lesson
- **Current?** Current (names Opus 5.5). **28 December 2026:** How Research works still holds, but the help article was last updated on 3 December and names Opus 5.5, which Opus 5.6 replaced on 21 December, so the model it uses today is unconfirmed; the Claude 101 lesson cited here is gone, and the tutorial that replaced it lists the Ultra plan too.
- **Bears on:** For a school paper, Research gives a cited starting map, not finished reading. Anyone who keeps some accounts (for example Google) separate from Claude should know Research can use connected tools without asking each time. (helper's inference)

#### G2. Pick the right tool: web search for a fact, Thinking for reasoning, Research for wide gathering
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-06-02 | checked: 2026-12-28 | shelf: 120d | about: search, thinking, claude-app | see: G9

- **What it says:** Web search suits simple facts needing one or two tool calls. Extended thinking suits hard reasoning that doesn't need the web (math, debugging, logic). Research suits wide gathering that needs five or more tool calls over 1 to 3 minutes (Claude 101 said a few minutes or more; see "Where sources disagree"). Research plus thinking suits big projects and gives a longer report. Claude 101 adds "enterprise search" for questions about an organization's own documents.
- **Source:** "When should I use web search, extended thinking, and research?", https://support.claude.com/en/articles/11095361-when-should-i-use-web-search-extended-thinking-and-research (updated 2 June 2026); "Research for deep dives" (URL above). Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** June 2026. **28 December 2026:** The choice between the three still holds, but the time given for Research is probably too short (G9), current Opus and Sonnet models always think, so how hard is set by the effort level, and the Claude 101 lesson cited here is gone.
- **Find on page:** "five or more tool calls over 1-3 minutes"
- **Bears on:** A physics problem set needs Thinking. A background section for a history paper may need Research. (helper's inference)

#### G3. A Research prompt should give goals, the sections you want, and limits
- **Track:** status: partly | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: search, prompting | see: G9

- **What it says:** Because a run takes minutes, put effort into the prompt: specific goals, the sections or structure you want, and limits (time period, region, scope). You can ask Claude to help write the Research prompt first. Citations make checking easy.
- **Source:** "Research for deep dives" (URL above), "Tips for effective Research prompts". Read 9 November 2026. That address now opens "Using Research", https://academy.claude.com/tutorials/using-research, read in full 28 December 2026.
- **Kind:** Academy course lesson
- **Current?** Partly. **28 December 2026:** The lesson was removed and its address now opens the Using Research tutorial (https://academy.claude.com/tutorials/using-research). That still says to take time over a detailed prompt, outline the sections you want, name the kinds of source you prefer and give relevant details, and that citations are easy to check (G9). It does not give the tips on limits (time period, region, scope) or on having Claude write the prompt first, and neither does the Research help article. Nothing contradicts them, and Anthropic still gives the second as general prompting advice (`Prompting.md`, F6).
- **Find on page:** "outlining the sections we want in a final report"
- **Bears on:** For a paper, ask for structure that matches your outline and a section on where sources disagree. (helper's inference) More detail is in "Prompting.md".

#### G4. Planning a literature review: a reading order, testing your own claims, and checking key quotes yourself
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: science, citations, connectors

- **What it says:** With the PubMed connector, Claude searches recent papers on your questions and builds a reading guide in phases (reviews first, then mechanism and trial papers, then gaps and contradictions). Follow-ups: test whether a pattern you want to claim holds across the papers and flag exceptions; look into why two papers disagree; search to fill a gap. Tip: check any quote central to your argument against the original paper before handing work in, using Claude to find the passage but checking the wording yourself.
- **Source:** "Plan your literature review", https://academy.claude.com/use-cases/plan-your-literature-review (undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current. **28 December 2026:** The page still says to check the exact wording of any central quote yourself.
- **Find on page:** "double-check any quote that's central to your argument"
- **Bears on:** Claude finds the passage and you check the exact words: that is the rule for every quote in a school paper. (helper's inference)

#### G5. Mapping a stack of readings by argument, and paying attention where your view differs
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: science, learning-with-ai

- **What it says:** After reading many papers, ask Claude to map who agrees with whom and where the real disagreements are. This gets clusters by argument with tension lines and each camp's blind spots, not a topic tree. The map is one reading. Where you would group a paper differently is either your mistake or the start of your own argument, so tell Claude and it redraws. A follow-up asks Claude to draft a "state of the debate" section from the map, one paragraph per cluster, which you edit.
- **Source:** "Map your lit review mid-conversation to surface the underlying debate", https://academy.claude.com/use-cases/map-your-lit-review-mid-conversation (undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current; the example is a graduate student. **28 December 2026:** The page still says this and names no model.
- **Bears on:** The map step builds understanding. Whether Claude may draft the section depends on the course's rules (B6). (helper's inference)

#### G6. Check a paper's statistics by rerunning them on its data
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: science, data, accuracy

- **What it says:** Give Claude a paper and its data. It lists every reported statistic, reruns each, and builds a workbook showing what the paper says, what the data gives, and whether they match. The example found a sample-size mismatch, a units error, and the wrong test. Follow-ups: check figures against the data, and "teach me what warning signs I should look for" (sample text). Tip: start in a field you know, so you can tell real errors from field habits.
- **Source:** "Verify statistics from raw data", https://academy.claude.com/use-cases/verify-statistics-from-raw-data (undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current. **28 December 2026:** The page still describes the same check and the same errors found.
- **Bears on:** Useful for a science project that relies on one key study. Claude's recalculations need the same spot-check as F5. (helper's inference)

#### G7. [Replaced 28 Dec 2026, see G8] A connector for peer-reviewed articles with citations and DOI links (Scholar Gateway, by Wiley) (added after first check)
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: science, connectors, citations | see: G8

- **What it says:** The Scholar Gateway connector (beta) searches Wiley journals and research databases. It covers over 3 million articles across key science, technology, engineering and math (STEM) subjects, including over 300 life-sciences journals with over 900,000 articles. It gives authenticated access to the most relevant snippets of papers, not whole papers, and answers grounded in them with citations, DOI links and full source details, so you can check that claims come from published research instead of Claude's general knowledge. For now it covers Wiley content only; other publishers are planned. Access needs a Wiley subscription that allows AI use (existing subscribers upgrade after a trial). Individual users connect it under Settings, then Connectors, and sign in with a Wiley account. It can also be used from Claude Code. The listed uses are literature reviews and keeping up with recent research.
- **Source:** "Using the Scholar Gateway Connector in Claude", https://academy.claude.com/tutorials/using-the-scholar-gateway-connector-in-claude (undated). Read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current; beta. **28 December 2026:** The page was rewritten: there is now a free plan with a monthly limit, and the coverage and access rules given above are out of date (G8).
- **Bears on:** For a science project, if a school or library provides access, this gives sources you can cite and check. It returns snippets, so read the full paper before relying on a claim. It covers one publisher, so it is not a full search of the literature, and quotes still need checking against the paper (G4). (helper's inference) PubMed (G4) is the other research connector shown on the Academy for literature reviews.

#### G8. Scholar Gateway, the Wiley connector for journal articles, now has a free plan
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: science, connectors, citations
- **What it says:** The connector lets Claude search millions of articles from more than 2,000 Wiley journals in the sciences, health, social sciences and humanities. It returns the most relevant snippets, with citations and DOI links (permanent links to the article). You can start on Wiley's free plan, which limits searches per month; a paid plan allows more, and students at a subscribing institution can use their school email. Opening a full article may still need a subscription. It covers Wiley only.
- **Source:** Using the Scholar Gateway Connector in Claude, https://academy.claude.com/tutorials/using-the-scholar-gateway-connector-in-claude, "What this integration provides" and "Who can access the Scholar Gateway integration". Undated. Read in full.
- **Kind:** documented. Anthropic tutorial about a partner's product.
- **Current?** Yes. It replaces G7, which described an earlier version of the same page: mostly science and medicine, and a Wiley subscription needed.
- **Bears on:** Now worth trying for a history or social science paper too. Claude sees snippets, so read the article itself before you cite it (G4). (helper's inference)
- **Find on page:** "more than 2,000 Wiley journals"

#### G9. A Research run usually takes 5 to 15 minutes and can take 45, so write the request with care
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: search, prompting, claude-app
- **What it says:** The tutorial says to outline the sections you want in the report, the kinds of source you prefer, and the relevant details. If you don't, Claude asks questions before it starts. Most reports are done in 5 to 15 minutes; harder ones can take up to 45. It runs in the background, and the report has citations you can check.
- **Source:** Using Research, https://academy.claude.com/tutorials/using-research, video transcript, now shown on the page. Undated. Read in full.
- **Kind:** documented. Anthropic tutorial; the times are its own statement, with no measurements.
- **Current?** Probably. The page is live, and the old Claude 101 lesson on Research (G3) now leads to it, but the video describes the older app, with a separate Research button. A help article from June 2026 says 1 to 3 minutes (G2); expect the longer time.
- **Bears on:** Start it early, and paste in your outline so the report comes back in the order you need. (helper's inference)
- **Find on page:** "Most reports are completed in 5 to 15 minutes"

### H. Setting up a class or school project

#### H1. Anthropic gives no single setup for a school project, but the pieces are there
- **Track:** status: current | by: Claude research helper, from Anthropic pages | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: learning-with-ai, context

- **What it says:** No page lays out how a student should set up a class or project. Taken together, the sources offer: a learning context document with your school's AI policy (B7); one Project per assignment or topic (A3) or per subject for practice (F8); study instructions per kind of task, tested for slipping (B8); uploading the rubric and source files (F9); keeping visuals and maps as artifacts (F2, G5); a weekly journal (B9); a personal AI policy with red lines (B10); a log of kept and rejected output plus chat links (E1); and a diligence statement at the end (C1, C2).
- **Source:** Assembled from the pages cited in the findings above.
- **Kind:** Synthesis (helper's inference)
- **Current?** Yes, as far as a search can show. **28 December 2026:** No Anthropic page giving one setup for school was found today. The nearest is the Claude 101 lesson on projects (https://academy.claude.com/courses/claude-101/introduction-to-projects), which gives general steps: name the project, describe the goal, add the files that matter. All its examples are from work. The help page for university students (A6) lists uses, not a setup. This is a conclusion drawn from many pages, so it has no "Find on page" words.
- **Bears on:** A possible layout for any school project folder (helper's inference): `Context` (learning context, policy, rubric), `Sources` (originals), `Notes and maps`, `Drafts`, and `AI log` (what Claude did, what you kept or changed, how you checked). Projects themselves are covered in `Files, memory and organization.md`.

## Changes since the 31 October research

- `Working with the person.md` said no help article on Learning mode in Claude.ai could be found. That is still true on 9 November 2026 (A4). Claude 101's line about Learning mode repeats the April 2025 announcement, so it isn't a change.
- The 2025 students report (cited in `Working with the person.md`) now shows a metadata modified date of 23 October 2026; its findings are unchanged.
- The Research help article says Research runs on Opus 5.5 with Opus 4.8 as fallback, and lists an Ultra plan among paid plans (G1). (Not recorded on 31 October: `Accuracy, invention and sources.md` logged that article as having no relevant content, so this may not be a change.)
- Not in the 31 October files, and relevant here: the coding-skills trial (D3, January 2026), the discernment report (D4, September 2026), Claude for Teachers and K-12 terms (A2, July and August 2026), the Consumer Terms age rule and the age-assurance articles (A1), and the inline-visuals student guide (F1).

## Where sources disagree

- **Drafts for applications.** The student career lesson says Claude "can even write drafts that you take bits and pieces from" (B11). Anthropic's candidate guidance, as an employer, says to write the first draft yourself (in `Working with the person.md`). Both require the experiences to be real.
- **Who stands behind the work.** The diligence-statement FAQ says you decide how much you stand behind and can tell readers to read a piece with care (C3). The student course says you must be able to explain and stand by everything you hand in (B6). The first is written for professionals; for graded school work the second is stricter.
- **Repeat instructions or test for slipping.** "Map your understanding" says Opus keeps to instructions without reminders (F5). The student course says to test whether the tutor role slips into giving answers and adjust (B8), and in one course an older OpenAI model told to give hints could be pressed for more (D8). These fit together: state it once, then check it held.
- **Hints or answers.** The student course wants Claude to ask questions instead of giving answers (B3, B8), and the proof-course authors favour feedback on your own attempt (D8). Outside trials are mixed: in one, immediate answers with explanations beat hints first, and in another, making students try first brought no significant gain (`Education and learning.md`, D4).
- **Use cases that draft, versus the learning lessons.** Several use cases end with Claude drafting the deliverable for you to edit (a lit-review section, a report paragraph, speaker notes: G5, F6, F9). The student course says AI should be "a coach, not a substitute player". The use cases are mostly written for adults and graduate students. The course ties the choice to the learning goal and the school's policy.
- **How long Research takes.** The help article on choosing tools, dated June 2026, says 1 to 3 minutes (G2). The Using Research tutorial, undated, says most reports take 5 to 15 minutes and some up to 45 (G9). Neither gives measurements; plan for the longer time.

Settled since November: "Map your understanding" no longer names an older model (F5), and the help article and the Using Research tutorial both list the Ultra plan for Research (G1).

## What first-party sources don't cover

- **Students under 18.** Anthropic's consumer product is 18+ (A1). The K-12 products are for teachers (A2), and Claude for Education is for universities (A3). No Anthropic page found says how a high-school student may use Claude for schoolwork. The nearest page, "Responsible Use of Anthropic's Models: Guidelines for Organizations Serving Minors" (support article, 16 March 2026), is for organizations whose products built on Anthropic's API let minors use them directly. It asks them for safeguards such as age verification, content filtering, a child-safety system prompt, compliance with laws like COPPA, and telling users they are talking to an AI. It doesn't address students using Claude.ai or schools. Searched: "Anthropic high school students teens Claude age requirement 18 education"; read the K-12 terms and the Consumer Terms.
- **How to turn on Learning mode in Claude.ai.** No help article. Searched: "Claude learning mode students" on Anthropic sites; "support.claude.com learning style 'learning' style students guided questions Claude.ai"; "'learning mode' Claude now available all users Claude.ai 'learning' style"; help-centre searches for "learning" and "styles".
- **How to cite or credit Claude in a school paper** (MLA, APA, footnotes). Only the diligence statement (C1) covers disclosure. Searched: "how to cite Claude in academic paper Anthropic guidance citation" (returned only the API Citations feature).
- **Using Claude during tests, or in timed or proctored work.** Only the policy exercise's suggestion to list situations where you work alone, such as exams and showing mastery (B10).
- **A full school project setup.** Only pieces exist (H1). Searched Academy: "organize a class project with Projects course notes syllabus"; "rubric upload assignment instructions school project drafts sources notes"; "study for an exam quiz me homework essay feedback student".
- **Measured long-term learning outcomes** with Claude. Anthropic says it lacks this evidence (D6). Its only trial found measured understanding straight after the task (D3). Outside trials, on other companies' models, are in D8 and `Education and learning.md`.

## Sources

- AI Fluency for students (course page), https://academy.claude.com/courses/ai-fluency-for-students, undated, read 9 November 2026
- Welcome to AI Fluency for students, https://academy.claude.com/courses/ai-fluency-for-students/welcome-to-ai-fluency-for-students, undated, read 9 November 2026
- AI Fluency Framework (students), https://academy.claude.com/courses/ai-fluency-for-students/ai-fluency-framework, undated, read 9 November 2026
- AI as a learning partner, https://academy.claude.com/courses/ai-fluency-for-students/ai-as-a-learning-partner, undated, read 9 November 2026
- AI in career planning, https://academy.claude.com/courses/ai-fluency-for-students/ai-in-career-planning, undated, read 9 November 2026
- Being the human in the loop, https://academy.claude.com/courses/ai-fluency-for-students/being-the-human-in-the-loop, undated, read 9 November 2026
- Writing an AI diligence statement, https://academy.claude.com/tutorials/writing-an-ai-diligence-statement, undated, read 9 November 2026
- Visuals that appear as you study with Claude, https://academy.claude.com/tutorials/imagine-with-claude-student-guide, undated, read 9 November 2026
- Using Research, https://academy.claude.com/tutorials/using-research, undated, read 9 November 2026 (video only) and 28 December 2026 (with transcript)
- Use Claude for Education at your university, https://support.claude.com/en/articles/11139144-use-claude-for-education-at-your-university, 10 November 2026, read 28 December 2026
- See your monthly recap, https://support.claude.com/en/articles/15672559-see-your-monthly-recap, live, read 28 December 2026
- Supporting or Replacing Students' Reasoning? Cognitive Offloading in AI-Assisted Proof Learning, https://arxiv.org/abs/2610.31481, 22 October 2026, read in part 28 December 2026
- Research for deep dives (Claude 101), https://academy.claude.com/courses/claude-101/research-mode-for-deep-dives, undated, read 9 November 2026
- What is Claude? (Claude 101), https://academy.claude.com/courses/claude-101/what-is-claude, undated, read 9 November 2026
- Anthropic Education Report: How people check Claude's work, https://academy.claude.com/tutorials/discernment-toolkit, 10 September 2026, read 9 November 2026
- Getting good at Claude: A research-backed curriculum, https://academy.claude.com/tutorials/getting-good-at-claude-a-research-backed-curriculum, undated (2026), read 9 November 2026
- Claude for Teachers in action, https://academy.claude.com/tutorials/claude-for-teachers-in-action, undated, read 9 November 2026
- Teaching AI Fluency (course page), https://academy.claude.com/courses/teaching-ai-fluency, undated, read 9 November 2026
- The Delegation-Diligence loop, https://academy.claude.com/courses/teaching-ai-fluency/the-delegation-diligence-loop, undated, read 9 November 2026
- The Description-Discernment loop, https://academy.claude.com/courses/teaching-ai-fluency/the-description-discernment-loop, undated, read 9 November 2026
- How do we assess the 4Ds?, https://academy.claude.com/courses/teaching-ai-fluency/how-do-we-assess-the-4ds, undated, read 9 November 2026
- Designing assignments for AI Fluency, https://academy.claude.com/courses/teaching-ai-fluency/designing-assignments-for-ai-fluency, undated, read 9 November 2026
- AI's impact and your discipline, https://academy.claude.com/courses/teaching-ai-fluency/ai-s-impact-and-your-discipline, undated, read 9 November 2026 (read; it repeats D2 and E2 from the teacher's side, so it is not cited separately)
- AI Fluency for educators (course page), https://academy.claude.com/courses/ai-fluency-for-educators, undated, read 9 November 2026
- Applying AI Fluency to course design and learning outcomes, https://academy.claude.com/courses/ai-fluency-for-educators/applying-ai-fluency-to-course-design-and-learning-outcomes, undated, read 9 November 2026
- Applying AI Fluency to learning materials and assignments, https://academy.claude.com/courses/ai-fluency-for-educators/applying-ai-fluency-to-learning-materials-and-assignments, undated, read 9 November 2026
- AI Fluency for pK–12 educators (course page), https://academy.claude.com/courses/ai-fluency-for-k-12-educators, undated, read 9 November 2026
- AI's constitution, pedagogy, and you, https://academy.claude.com/courses/ai-fluency-for-k-12-educators/ai-s-constitution-pedagogy-and-you, undated, read 9 November 2026
- Apply a formula as you learn it, https://academy.claude.com/use-cases/apply-a-formula-as-you-learn-it-in-chat-with-claude, undated, read 9 November 2026
- Map your understanding and build lessons from the gaps, https://academy.claude.com/use-cases/map-your-understanding-and-build-lessons-from-the-gaps, undated, read 9 November 2026
- Visualize the mechanism behind an explanation mid-chat, https://academy.claude.com/use-cases/visualize-the-mechanism-behind-an-explanation-mid-chat, undated, read 9 November 2026
- Chart your data in conversation with Claude before you commit to a reading, https://academy.claude.com/use-cases/chart-your-data-before-you-commit, undated, read 9 November 2026
- Map your lit review mid-conversation to surface the underlying debate, https://academy.claude.com/use-cases/map-your-lit-review-mid-conversation, undated, read 9 November 2026
- Plan your literature review, https://academy.claude.com/use-cases/plan-your-literature-review, undated, read 9 November 2026
- Debate practice with feedback, https://academy.claude.com/use-cases/debate-practice-with-feedback, undated, read 9 November 2026
- Turn research into presentations, https://academy.claude.com/use-cases/turn-research-into-presentations, undated, read 9 November 2026
- Build interactive diagram tools, https://academy.claude.com/use-cases/build-interactive-diagram-tools, undated, read 9 November 2026
- Bring your whiteboard lesson to life, https://academy.claude.com/use-cases/bring-your-whiteboard-lesson-to-life, undated, read 9 November 2026
- Plan your career path, https://academy.claude.com/use-cases/plan-your-career-path, undated, read 9 November 2026
- Using the Scholar Gateway Connector in Claude, https://academy.claude.com/tutorials/using-the-scholar-gateway-connector-in-claude, undated, read 9 November 2026
- Turn text threads to researched notes, https://academy.claude.com/use-cases/turn-text-threads-to-researched-notes, undated, read 9 November 2026
- Practice case interviews with feedback, https://academy.claude.com/use-cases/practice-case-interviews-with-feedback, undated, read 9 November 2026
- Create custom course materials, https://academy.claude.com/use-cases/create-custom-course-materials, undated, read 9 November 2026
- Compare and analyze competing options, https://academy.claude.com/use-cases/compare-and-analyze-competing-options, undated, read 9 November 2026
- Verify statistics from raw data, https://academy.claude.com/use-cases/verify-statistics-from-raw-data, undated, read 9 November 2026
- Use research on Claude, https://support.claude.com/en/articles/11088861-use-research-on-claude, undated, read 9 November 2026
- When should I use web search, extended thinking, and research?, https://support.claude.com/en/articles/11095361-when-should-i-use-web-search-extended-thinking-and-research, 2 June 2026, read 9 November 2026
- Consumer Terms of Service, https://www.anthropic.com/legal/consumer-terms, effective 8 October 2025, read 9 November 2026
- Responsible Use of Anthropic's Models: Guidelines for Organizations Serving Minors, https://support.claude.com/en/articles/9307344-responsible-use-of-anthropic-s-models-guidelines-for-organizations-serving-minors, 16 March 2026, read 9 November 2026
- Minimum age requirement access restriction, https://support.claude.com/en/articles/13117299-minimum-age-requirement-access-restriction, 16 March 2026, read 9 November 2026
- Age assurance on Claude, https://support.claude.com/en/articles/15171100-age-assurance-on-claude, 18 May 2026, read 9 November 2026
- Claude Code power user tips, https://support.claude.com/en/articles/14554000-claude-code-power-user-tips, undated, read 9 November 2026
- Introducing Claude for Education, https://www.anthropic.com/news/introducing-claude-for-education, 2 April 2025 (modified 14 October 2026), read 9 November 2026
- Advancing Claude for Education, https://anthropic.com/news/advancing-claude-for-education, 9 July 2025 (modified 14 October 2026), read 9 November 2026
- Introducing Claude for Teachers, https://www.anthropic.com/news/claude-for-teachers, 14 July 2026, read 9 November 2026
- Claude for higher education, https://claude.com/solutions/education (redirected from https://www.anthropic.com/education), undated, read 9 November 2026
- Claude for Teachers, https://claude.com/solutions/teachers, undated, read 9 November 2026
- Terms of Service: US K-12, https://anthropic.com/legal/k12-terms, effective 28 August 2026, read 9 November 2026
- Learning Output Style (plugin), https://claude.com/plugins/learning-output-style, undated, read 9 November 2026
- Anthropic's approach to teaching and learning AI, https://claude.com/resources/articles/anthropics-approach-to-teaching-and-learning-ai, 20 August 2026, read 9 November 2026
- Anthropic Education Report: How University Students Use Claude, https://www.anthropic.com/research/anthropic-education-report-how-university-students-use-claude, 8 April 2025 (modified 23 October 2026), read 9 November 2026
- Education Report: How educators use Claude, https://www.anthropic.com/research/anthropic-education-report-how-educators-use-claude, 27 August 2025, read 9 November 2026
- How AI assistance impacts the formation of coding skills, https://www.anthropic.com/research/AI-assistance-coding-skills, 29 January 2026 (modified 20 October 2026), read 9 November 2026
- Anthropic 2026 Public Benefit Report, https://www-cdn.anthropic.com/a9ceec76a54d28d27affffcdab6faf7c142cd587.pdf, undated (on or after September 2026), read 9 November 2026
