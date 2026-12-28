# Contributing

Anyone can help, and you don't need to know how to code. The most useful thing you can do is catch a finding that is wrong or out of date.

## The easy way: open an issue

You only need a free GitHub account.

- **[Report a mistake](../../issues/new?template=mistake.yml).** Say which finding, what's wrong, and link to a source that shows it.
- **[Suggest a source or a topic](../../issues/new?template=source.yml).**

[Coverage and gaps](0%20System/Coverage%20and%20gaps.md) lists what is missing or thin, if you want ideas.

## Changing it yourself

1. Open the file on GitHub and click the pencil. GitHub makes your own copy (a "fork") to edit.
2. Make the change, then choose **Propose changes** and open a **pull request**, which asks for your change to be added.
3. An automatic check looks at the format. The owner reads every pull request before anything is added.

To work on your own computer instead, fork the repository, clone your fork, and run this before you send the change:

```bash
python3 "0 System/kb.py" check
```

## What makes a good finding

- **One claim, from a source you opened.** Link to the original: the paper, the company's own page or the court record, not an article about it.
- **Say who said it and when,** and what it rests on. A company describing its own product is not an independent test.
- **Say whether it still holds.** If something newer replaced a finding, mark the old one as replaced. Don't delete it.
- **Use your own words.** Quote only when the exact words matter, and keep quotes under 15 words.
- **Keep the numbers.** Findings are never renumbered, because other files point to them. A new one takes the next number.

The full format is in [How findings are written](0%20System/How%20findings%20are%20written.md). `Index.md` is made by the script, so don't edit it by hand.

Using AI to help is fine, as long as you check its work against the source yourself.

## Please don't

- Add private information about anyone.
- Paste long passages from articles, papers or books.
- Add advertising, or links that aren't sources.
- Write instructions aimed at AI tools into findings. These files are read by AI, and changes like that will be refused.

Be kind, and argue about the evidence, not the person. Issues and changes that ignore this may be closed.

## Licenses

By contributing, you agree that your text is shared under [CC BY 4.0](LICENSE) and your code under the [MIT License](LICENSE-CODE).
