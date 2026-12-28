# AI Research

**What is known about AI, who said it, when, and whether it still holds.**

More than 5,600 findings in 100 files, drawn from about 6,200 pages: company documentation, research papers, expert blogs, court records, surveys and news. It covers how AI works, the companies and their models, agents, safety, science, law, jobs, money and history, with extra depth on using and building with Claude.

AI changes weekly, and most notes about it go stale without anyone noticing. Here every claim carries its source, its date and a plain statement of whether it is still true. Claims that have been overtaken say so in their title.

## Start here

- **[Right now](Right%20now.md)**: today's models, prices and news on one page.
- **[Index](Index.md)**: every file, with a line on what it covers.
- **Any topic file**: read "In short" and "Where sources disagree" at the top, then look up the findings they point to.

## What's inside

| Folder | What it covers |
|---|---|
| [1 Models](1%20Models) | Claude's current models, choosing one, and the Claude app |
| [2 Prompts, instructions and skills](2%20Prompts,%20instructions%20and%20skills) | Prompting, instruction files, skills, plugins and connectors |
| [3 Designing AI systems and agents](3%20Designing%20AI%20systems%20and%20agents) | When to use agents, helpers, permissions and hard rules |
| [4 Files, memory and context](4%20Files,%20memory%20and%20context) | What Claude remembers, and organizing projects and long chats |
| [5 Checking, judging and accuracy](5%20Checking,%20judging%20and%20accuracy) | Testing changes, AI judges, made-up facts and flattery |
| [6 Working with Claude day to day](6%20Working%20with%20Claude%20day%20to%20day) | Handing over work, learning, privacy and safety |
| [7 Writing and making things](7%20Writing%20and%20making%20things) | Writing quality, documents, slides and design |
| [8 Building software](8%20Building%20software) | Claude Code and the Claude Platform |
| [9 Earlier notes](9%20Earlier%20notes) | The first notes, from October 2026, kept as they were |
| [10 How AI works](10%20How%20AI%20works) | From the basics to training, reasoning and why models fail |
| [11 Inside models](11%20Inside%20models) | Interpretability, and what is known about introspection and consciousness |
| [12 Safety and security](12%20Safety%20and%20security) | Alignment, control, incidents, cybersecurity and the big-risk debate |
| [13 Labs and models](13%20Labs%20and%20models) | Anthropic, OpenAI, Google and the rest, and how models are compared |
| [14 Agents](14%20Agents) | Long-running agents, coding agents, computer use and teams of agents |
| [15 Beyond text](15%20Beyond%20text) | Images, video, voice and world models |
| [16 AI in use](16%20AI%20in%20use) | Science, medicine, education, business and creative work |
| [17 AI and society](17%20AI%20and%20society) | Law, jobs, copyright, elections, privacy and mental health |
| [18 Chips, data centers and money](18%20Chips,%20data%20centers%20and%20money) | What AI runs on and who pays for it |
| [19 History and future](19%20History%20and%20future) | How AI got here, and forecasts of where it goes |
| [20 People and reading](20%20People%20and%20reading) | Who is worth following, and what to read |

## What a finding looks like

> **B1. A tutor built for one Harvard physics course beat an active class over two lessons**
> - **Track:** status: partly | by: Harvard (Gregory Kestin, Kelly Miller and others) | from: expert | published: 2024 | checked: 2026-12-28 | see: C1
> - **What it says:** 194 students each took one lesson with an AI tutor and one in an active-learning class. Median scores afterwards were 4.5 with the tutor and 3.5 in class…
> - **Source:** AI Tutoring Outperforms Active Learning (preprint), with the link and which parts were read
> - **Kind:** measured. Randomized; the authors built the tutor and taught the course.
> - **Current?** The result stands for short, tailored lessons. It has not been shown for longer use or broad tests.

The status is one of `current`, `partly`, `disputed`, `replaced` or `history`. The full format is in [How findings are written](0%20System/How%20findings%20are%20written.md).

## Using it with Claude

[Download it as a zip](https://github.com/henryhaas1/ai-research/archive/refs/heads/main.zip), or copy it with Git as below. Then open the folder in [Claude Code](https://code.claude.com/docs), then ask your question.

```bash
git clone https://github.com/henryhaas1/ai-research.git
```

Claude searches the library first, tells you who a claim comes from and how old it is, and goes to the web when the library is out of date. Say "update the research" to bring your copy up to date. A script finds which pages are new or changed, so Claude reads only those.

## Searching it without AI

The script needs Python 3 on a Mac or Linux, and nothing else to install. Reading PDFs from the web also needs `pdftotext`.

```bash
python3 "0 System/kb.py" search "AI tutors learning"
python3 "0 System/kb.py" show "Education and learning" B1
python3 "0 System/kb.py" who "METR"
```

Run it with no command to see everything it can do.

## How far to trust it

- **AI did the research.** Claude agents read the sources and wrote the findings. A second Claude then compared the most important findings in nearly every file with their sources. In a typical file it found a few that could mislead and corrected them. Not every finding was compared, so some mistakes remain. **Open the source before relying on anything important.**
- **It leans toward Anthropic.** Its pages were read first, about two in five findings come from it, and Claude, which it makes, did the work. Each finding names its source, and a company describing its own product is not treated as an independent test.
- **Some things go stale fast.** Prices, limits and "which model is best" are marked to be looked at again after 30 days.
- **Three subjects have no file:** AI misuse, robots and self-driving, and government and defense. [Coverage and gaps](0%20System/Coverage%20and%20gaps.md) says why, and lists what else is thin.

This is an independent project. It is not made or endorsed by Anthropic or anyone else it cites.

## Contributing

Found something wrong, out of date or missing? [Open an issue](../../issues/new/choose), or propose the change yourself. You don't need to know how to code. [CONTRIBUTING](CONTRIBUTING.md) explains both.

## Reusing it

You can copy, share, change and build on this, including for paid work.

- **The research** is under [CC BY 4.0](LICENSE). Give credit, link to the license, and say if you changed anything. For example: "From AI Research by henryhaas1 (github.com/henryhaas1/ai-research), CC BY 4.0."
- **The code** (`0 System/kb.py`) is under the [MIT License](LICENSE-CODE).

Short quotes from sources still belong to the people who wrote them.
