---
name: update-research
description: Bring this AI research folder up to date, or add research on one topic. Use when the user says "update the research", "what's new in AI", "a new model came out", "add research on X", or asks whether the folder is current.
---

# Update the research

The point is to read only what is new or changed. The script works out what that is without using AI. `kb` below means `python3 "0 System/kb.py"`, run from the folder's root.

Read `0 System/How findings are written.md` first. Use Sonnet for researchers and Opus for thinkers.

## A regular update

1. **`kb next`.** If an earlier update was left unfinished, carry on with it. Otherwise run **`kb update`**. It makes a backup, reads the feeds, re-reads every cited page and writes a worklist, most important first. It re-reads thousands of pages, so allow 10 to 50 minutes and run it in the background; if it stops partway, run it again and it carries on.
2. **Record what changed in the world.** `kb next --new` lists every page published since last time. Look through it for things that make older findings wrong: a new model, a price change, a new law, a product renamed. Also search the web for AI news since the last entry in `What changed.md` (or the last 30 days if there is none), since not everything has a feed. For each: `kb event 2026-12-21 "Opus 5.6 replaced Opus 5.5" --about opus-5.5,claude-lineup`. Tag what was replaced, not only what is new: the old model, plus `claude-lineup` or `frontier-lineup`, and `pricing` or `limits` if those moved. The full list of tags is in `config.json`. The command prints every finding that now needs another look; if it prints none, check the tag. This step catches advice that went stale while its own page stayed the same, so don't skip it.
3. **Work through the list.** Start Sonnet researchers, each with a few related items, the file those belong in, and `How findings are written.md`. For a changed page, they look at the finding (`kb show`), open the page, and say whether the claim still holds, with new "Find on page" words. They return finished findings as text; only you edit the topic files, so two helpers never write to the same one. They read pages with `kb fetch URL`.
4. **Decide what each new finding does to the old ones.** News about a model or company goes in folder 13, how to use Claude in folders 1 to 8, and `Index.md` shows the rest. An Opus thinker reads the new findings beside the file they belong to and says which are new, which replace or dispute an old one, and which add nothing. Update statuses and titles as the guide describes. When a finding still holds, move its `checked` date and say why in **Current?** if the reason changed.
5. **Rewrite the summaries that were touched, checking each line against its findings and never joining numbers from different tests:** the "In short" of each changed file, its "Where sources disagree" (in the first check this was the part most often out of date: take out disputes the live pages have since settled), and `Right now.md` if anything in it moved.
6. **Close each item:** `kb done 3`, or `kb drop 3 "reason"`.
7. **Check:** `kb verify "path to file"` for each changed file, then `kb check`, then `kb index`.
8. **Add an entry to the top of `What changed.md`:** the date, what is new, what it replaced, and what was left for next time. Give the user the same in a few plain sentences.
9. **Save it to GitHub** as `CLAUDE.md` describes, with a message like "Weekly update, 3 January 2027".

A weekly update should take about 40 items. If more are waiting, do the most important and say how many are left; anything overdue is already marked LOOK AGAIN wherever it shows up.

## One topic

`kb search` first, to see what is here. Research the gap, add findings to the right file, then steps 5, 7 and 8. A new file needs a line in `0 System/Coverage and gaps.md`.

## When something seems off

- A lost "Find on page" phrase means look, not wrong. Pages get reworded.
- A page that could not be read is unknown, not gone.
- If a feed fails twice, find its new address and fix it in `0 System/config.json`.
