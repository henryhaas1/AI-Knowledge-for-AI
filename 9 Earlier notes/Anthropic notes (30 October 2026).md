# Anthropic's guidance, as checked on 30 October 2026

The first set of notes, kept because later files refer back to it. Two research helpers read only Anthropic's own pages on 30 October 2026. Quotes are as the helpers' fetches returned them. "Live doc" means an undated page that was current when it was read. Every point was re-checked the next day in `Re-check of the 30 October notes.md`.

## Instruction files and rules

- **Keep CLAUDE.md short.** "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." Also: "if two instructions contradict each other, Claude may pick one arbitrarily." Source: https://code.claude.com/docs/en/memory (live doc).
- **Every line costs attention.** "every line in it takes a little of Claude's attention on *every* task, whether it's relevant or not." Write down only "what Claude can't find by reading the repo, or what it would otherwise spend time rediscovering every session." Source: https://code.claude.com/docs/en/best-practices (live doc).
- **No emphasis words.** Under "What you can stop doing": "Add IMPORTANT or ALL CAPS". Current models "follow a plainly worded line, and piling on emphasis mostly makes Claude over-apply the rule." (best practices)
- **Rules are guidelines.** "`CLAUDE.md` is for guidelines, and Claude is allowed to decide a guideline doesn't apply." Rules that must never be broken belong in settings, hooks or permissions, and that set should stay small. (best practices)
- **When to add a rule:** when "Claude makes the same mistake a second time." A procedure, or anything that matters for only one part of the work, belongs in a skill or a separate file, not in CLAUDE.md. (memory page; features overview, https://code.claude.com/docs/en/features-overview)
- **Give the reason.** Explaining why an instruction exists "can give Claude more information about your goals"; Claude "can generalize from the explanation." Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (live doc).
- **Skills.** "Default assumption: Claude is already very smart." Match how specific a skill is to how fragile the task is. Create evaluations before writing long documentation. Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices (live doc).
  - The Fable 5 prompting page adds: "Skills developed for prior models are often too prescriptive for Claude Fable 5 and can degrade output quality."

## Context

- **More is not better.** "more context isn't automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as context rot." Source: https://platform.claude.com/docs/en/build-with-claude/context-windows (live doc).
- **Use the smallest set that matters.** Aim for "the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome." Don't "stuff a laundry list of edge cases into a prompt… We do not recommend this." Retrieve what you need when you need it, and have helpers return condensed results. Source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (29 September 2025).
- **Long documents:** put the documents first and the question last, and "ask Claude to quote relevant parts of the documents first before carrying out its task." (prompting best practices)

## Thoroughness and verification

- **Stop asking for double-checks.** "If your prompt contains explicit verification instructions… remove them: instructions like these cause over-verification on Claude Opus 5, and removing them reduces wasted tokens with no loss in quality." Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5 (live doc).
  - The Opus 5.5 page doesn't repeat this, but says the Opus 5 patterns "remain a reasonable starting point."
- **"Be thorough" is just words.** "`think step by step` or `be thorough` are ordinary prompt text rather than keywords. The main control for how hard Claude thinks is the effort level." (best practices)
- **"Keep going" lines backfire.** Telling Claude to "keep going, loop until done, don't be lazy": current models usually carry on without it, and "lines like that are more likely to cause over-work than fix a stall." (best practices, "What you can stop doing"; attribution corrected 30 October 2026: this line is about "keep going", not "be thorough")
- **General guidance can beat a script.** "A prompt such as 'think thoroughly' often produces better reasoning than a hand-written step-by-step plan." (prompting best practices)

## Fable 5

Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5 (live doc, read 30 October 2026).

- "Separate, fresh-context verifier subagents tend to outperform self-critique."
- "Skills developed for prior models are often too prescriptive for Claude Fable 5 and can degrade output quality."
- "Being readable and being concise are different things, and readability matters more." "If you have to choose between short and clear, choose clear."

## Judging work

- **Self-review is lenient.** Asked to evaluate their own work, agents "tend to respond by confidently praising the work." The fix: "Separating the agent doing the work from the agent judging it proves to be a strong lever." But even a separate judge is lenient at first. "Out of the box, Claude is a poor QA agent": it would "identify legitimate issues, then talk itself into deciding they weren't a big deal."
  - What helped: concrete criteria, scored examples, and tuning the judge by reading where it disagreed with a human.
  - Strip parts as models improve: "every component in a harness encodes an assumption about what the model can't do on its own."
  - Source: https://www.anthropic.com/engineering/harness-design-long-running-apps (24 March 2026).
- **Use another model to grade.** "Generally best practice to evaluate with a different model from the one used to generate the evaluated output." Use detailed rubrics, and a grader with thinking on for complex judgment. Source: https://platform.claude.com/docs/en/test-and-evaluate/develop-tests (live doc).
- **A fresh reviewer helps; plain delegation doesn't.** "A fresh reviewer does help, because it hasn't seen your reasoning, which is a different thing from delegating." Also: "A second session is also the easiest independent reviewer you can get." And: "A reviewer that's asked to find problems will always find *something*." (best practices)
- **Report everything, filter later.** If a review prompt says "only report high-severity issues", the model "might follow that instruction literally and report less; ask it to report everything and filter in a separate pass instead." (Opus 5 page)
- **Evals.** "20-50 simple tasks drawn from real failures is a great start." "grade what the agent produced, not the path it took." Source: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (9 January 2026).

## Helpers (subagents)

- **What a helper sees.** A helper that isn't a fork "doesn't see your conversation history", but it does load the CLAUDE.md files. The built-in Explore and Plan helpers are the exception. Source: https://code.claude.com/docs/en/sub-agents (live doc).
  - Tested locally in the Claude app, 30 October 2026: a general helper saw `CLAUDE.md` and the user's memory; an Explore helper saw only the memory profile.
- **Cost.** Multi-agent systems "use about 15× more tokens than chats." Each helper needs "an objective, an output format, guidance on the tools and sources to use, and clear task boundaries." Source: https://www.anthropic.com/engineering/multi-agent-research-system (13 June 2025).
- **Not smarter, just fresher.** A helper is "the same model… You get parallelism or a fresh pair of eyes out of it, but not a smarter answer." (best practices)

## Long chats

- **Restart rather than correct a third time.** "after two failed corrections run `/clear` and write a better prompt instead of a third." A third correction "mostly adds to a conversation that already contains two failed attempts for Claude to keep re-reading." (best practices)
- **Start from a written plan.** "Once SPEC.md exists, start a fresh session to build from it." (best practices)
- **Prefer a fresh window.** "consider starting with a brand new context window rather than using compaction." (prompting best practices)

## Replies to the user

- **Ask for short replies explicitly.** Opus 5's "default user-facing responses run longer… To control response length, prompt for it explicitly." In a long system prompt, "pair the instruction with a short reminder near the end." "Positive examples of the communication style you want tend to be more effective than instructions about what not to do." (Opus 5 page)
- **Cap only the final reply.** Capping the text between tool calls at 25 words "hurt coding quality and was reverted." So brevity rules belong on the final reply to the user, not on working text. Source: https://www.anthropic.com/engineering/april-23-postmortem.
