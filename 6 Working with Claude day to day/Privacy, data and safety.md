# Privacy, data and safety

This file covers what Anthropic says a person should know to keep their data, and themselves, safe when using Claude: what happens to what you type and upload (model training and the setting that controls it, how long chats are kept, who at Anthropic can see them, what feedback buttons send), the controls you have (deleting, exporting, sharing, incognito, memory), how to decide what to share at all (removing identifying details, matching the tool to how sensitive the data is, other people's data, what to do after a mistake), and prompt injection and the safety advice for Claude in Chrome, Cowork and connectors. It matters for any project, school, personal or coding, because the same few habits apply everywhere: share only what the task needs, know which settings are on, and treat anything Claude reads from outside (a web page, an email, a file) as possible trouble. Age and account rules are covered in "Learning and schoolwork.md" (finding A1); incognito and memory basics are in "The Claude app - surfaces, models and settings.md" (E5, E6); this file adds only what those don't say.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

## Contents

- Findings
  - A. What happens to what you share
  - B. Your controls: delete, export, share, incognito, memory
  - C. Deciding what to share, and what to do after a mistake
  - D. Prompt injection and safety when Claude acts for you
  - E. Age and accounts (pointer only)
- Where sources disagree
- What first-party sources don't cover
- Sources

## Findings

### A. What happens to what you share

#### A1. Anthropic's simple map: some of what you share lasts one chat, some stays in the product, a little can reach further, and there is usually a setting for each

- **What it says:** The Academy tutorial "What does AI know about me?" is built around a video. Its page text says people tell AI things they wouldn't broadcast (medical questions, money worries, nervous emails), and that your information can end up in four places. Some lasts only as long as the conversation, some persists inside the product, and a little could reach further. At every point there's usually a setting that puts you in control. The page text doesn't name the four places; the video does, and it couldn't be read here.
- **Source:** "What does AI know about me?", https://academy.claude.com/tutorials/what-does-ai-know-about-me (undated). Read 9 November 2026 (page text only; the video was not watched).
- **Kind:** Academy tutorial
- **Current?** Current.
- **Bears on:** A useful way to sort the rest of this file: the chat itself (section B), what the product keeps such as history and memory (B), and what can leave your account through training, feedback, sharing or connected services (A2 to A7, B3). (helper's inference)

#### A2. On Free, Pro and Max, training on your chats is a setting you choose; turning it off stops future use but not use already under way

- **What it says:** Since the 28 August 2025 update to the Consumer Terms and Privacy Policy, people on Free, Pro and Max (and Claude Code used from those accounts) choose whether their chats and coding sessions are used to train future models. New users chose at sign-up; existing users got a pop-up and had to choose by 8 October 2025. The setting is in Settings > Privacy (on desktop, web and mobile), labelled "Help Improve our AI models" in the help article. It applies to new or resumed chats. Turning it off means new chats and coding sessions, and previously stored ones, won't be used in future training. Data already in a training run that has started, or in a model already trained, stays there. Deleted chats aren't used for future training either way. The Privacy Policy and Consumer Terms state the rule as training unless you opt out through account settings.
- **Source:** "How do I change my model improvement privacy settings?", https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings (dated 3 August 2026); "Updates to Consumer Terms and Privacy Policy", https://www.anthropic.com/news/updates-to-our-consumer-terms (28 August 2025); "How long do you store my data?", https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data (dated 1 July 2026); Privacy Policy, https://www.anthropic.com/legal/privacy (effective 10 September 2026). All read 9 November 2026.
- **Kind:** Privacy Center articles; news post; legal policy
- **Current?** Current. The news post is from 2025, but the 2026 help articles say the same thing.
- **Plans:** The training articles (A2 to A6) name only Free, Pro and Max. Newer support pages list Ultra among the consumer plans too (for example "Who can view my conversations?", the Google Workspace connector article, memory, export, account deletion, Personal Finance and HealthEx). No page found states the training rules for Ultra directly, so this file doesn't extend them to it.
- **Bears on:** Check this setting once, early, on any account you use for sensitive work; it is the single biggest privacy choice on a personal plan. (helper's inference)

#### A3. Even with training off, three routes still send a chat onward: thumbs feedback, a safety flag, and programs you join

- **What it says:** The training article lists when consumer chats are used, including to improve models: you turned the training setting on; the conversation was flagged for safety review (then it may be used to improve detection and enforcement of the Usage Policy, including training models for the safeguards team); or you opted in some other way, such as the Trusted Tester Program. Feedback is its own route. A thumbs up or down stores the whole related conversation in a secured back end for up to 5 years, separated from your user ID (such as your email) before use. It may be used for analysis, research and training where the law permits, and it isn't combined with your other chats. The Consumer Terms say rating an output stores the related conversation as feedback, and that giving feedback is optional. The Privacy Policy repeats both exceptions to the opt-out: a safety flag, or material you explicitly report to Anthropic.
- **Source:** "Is my data used for model training?", https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training (dated 16 March 2026); Consumer Terms of Service, https://www.anthropic.com/legal/consumer-terms (effective 8 October 2025), sections on Materials and Feedback; Privacy Policy (as A2). All read 9 November 2026.
- **Kind:** Privacy Center article; legal terms and policy
- **Current?** Current.
- **Bears on:** The thumbs buttons are not a neutral "like": clicking one on a chat full of private details sends that whole chat to Anthropic for five years, whatever the training setting. On sensitive chats, give feedback in words in the chat instead, or not at all. (helper's inference)

#### A4. How long things are kept: deleted chats leave the back end within 30 days; training data up to 5 years; flagged content up to 2 years

- **What it says:** For Free, Pro and Max (and Claude Code from them):
  - A deleted chat leaves your history at once and is "Deleted from our back-end storage systems within 30 days".
  - With the training setting on, chats and coding sessions may be kept in de-identified form for up to 5 years in training pipelines (new or resumed chats only).
  - Feedback (thumbs, bug reports) is kept 5 years.
  - Chats flagged by automated safety systems: inputs and outputs up to 2 years, safety classification scores up to 7 years.
  - Incognito chats aren't used to improve Claude even with the setting on.
  - Anthropic may keep data longer where the law requires, to settle disputes or to fight Usage Policy violations; anonymized or de-identified data used for research may be kept longer.
  - Otherwise, Anthropic keeps personal data as long as reasonably necessary for the purposes in its Privacy Policy, and says you control your chats and can delete them at any time. The delete article says projects and account information stay until you delete them or the account. Neither page states how long chats you never delete are kept; only the nonprofit tutorial (for Team and Enterprise) says conversations stay in the account until the person deletes them.
  The 2025 news post adds that if you don't allow training, you continue with "our existing 30-day data retention period". The Claude Code data page says the same in its own words (a 30-day retention period for people who don't allow training).
- **Source:** "How long do you store my data?" (as A2); "Delete or rename a conversation", https://support.claude.com/en/articles/8230524-delete-or-rename-a-conversation (dated 10 August 2026); news post (as A2); Data usage, https://code.claude.com/docs/en/data-usage, "Data retention" (live doc, undated). All read 9 November 2026.
- **Kind:** Privacy Center and support articles; news post; Claude Code docs
- **Current?** Current. See "Where sources disagree" on what the 30-day figure covers.
- **Bears on:** Deleting a chat is real but not instant everywhere: allow 30 days, and know that copies already sent as feedback or flagged follow their own clocks. (helper's inference)

#### A5. Who at Anthropic can read your chats: by default no one, with named exceptions

- **What it says:** For consumer accounts, data is encrypted in transit and at rest, and the Privacy Center says "By default, Anthropic employees cannot access your conversations unless" you share it as feedback, or a review is needed to enforce the Usage Policy (then only designated Trust and Safety staff, on a need-to-know basis). A separate help article adds that if you allow training, access is limited to a small number of staff working on model training, after the link to your user ID is removed and sensitive data is filtered or obscured. That article also recommends being thoughtful about sharing highly sensitive details, naming financial details (such as social security, card or bank numbers), medical records, passwords and logins, and confidential documents.
- **Source:** "How does Anthropic protect the personal data of Claude users?", https://privacy.claude.com/en/articles/10458704-how-does-anthropic-protect-the-personal-data-of-claude-users (dated 16 March 2026); "I would like to input sensitive data into my chats with Claude. Who can view my conversations?", https://support.claude.com/en/articles/8325621 ("Updated over a week ago"). Both read 9 November 2026.
- **Kind:** Privacy Center and support articles
- **Current?** Current.
- **Bears on:** The list of things to be careful with (account numbers, medical records, passwords, confidential documents) is Anthropic's own; passwords and full account numbers almost never help a task, so they are the easiest to leave out. (helper's inference)

#### A6. When chats are used for training: the whole conversation goes in, raw connector content doesn't, sensitive data is filtered, and nothing is sold

- **What it says:** When a chat is used, training data can include the whole related conversation plus custom styles, conversation preferences and data from Claude in Chrome. Raw content from connectors (such as Google Drive or MCP servers) is left out, unless you copy it into the chat. Anthropic says it uses tools from its privacy-preserving research to filter or obscure sensitive data, separates opted-in chats from your user ID, and trains Claude not to repeat private information. It says the data is not used to contact people, build profiles, market to them, or sell to third parties: "Your data is used solely to make Claude better for everyone". The news post says the same about selling.
- **Source:** "Is my data used for model training?" (as A3); "How does Anthropic use personal data in model training?", https://privacy.claude.com/en/articles/10023555-how-does-anthropic-use-personal-data-in-model-training (dated 16 March 2026); news post (as A2). All read 9 November 2026.
- **Kind:** Privacy Center articles; news post
- **Current?** Current.
- **Bears on:** Pasting a connected document's text into the chat changes its status: connector reads are excluded from training, but pasted text is part of the conversation. If training is on, prefer letting Claude read through the connector. (helper's inference)

#### A7. Work plans (Team and Enterprise) follow different rules, and an organization's admins can see more than you might expect

- **What it says:** The 2025 consumer change does not apply to Claude for Work (Team and Enterprise), Claude Gov, Claude for Education or the API (news post). The details that follow come from the nonprofit tutorial and cover Team and Enterprise only; no page here describes Claude for Education's admin access. On Team and Enterprise, conversations, files and connected data aren't used for training by default, but thumbs feedback still submits the conversation unless an Owner turns the "Rate chats" setting off. Colleagues see a chat only if you share it, and admins can't browse chats in the app, but the Primary Owner can export every conversation, and, on Enterprise, the Compliance API and custom roles can reach content too. Memory is private to each person but included in organization exports. Incognito chats on these plans are kept 30 days for safety (longer under the organization's retention) and appear in owner exports (and, on Enterprise, in the Compliance API). The Consumer Terms add that if your account is linked to an employer's or organization's enterprise account, its administrator may be able to monitor it and see your materials.
- **Source:** "Claude for Nonprofits: Data handling and your AI use policy", https://academy.claude.com/tutorials/claude-for-nonprofits-data-handling-and-your-ai-use-policy, Phase 1 questions 2 to 4 and Phase 3 (undated); news post (as A2); "Use incognito chats", https://support.claude.com/en/articles/12260368-use-incognito-chats ("Updated over a week ago"); Consumer Terms (as A3). All read 9 November 2026.
- **Kind:** Academy tutorial; news post; support article; legal terms
- **Current?** Current.
- **Bears on:** On a school or work account, assume the organization can read what you write there, and keep personal matters on a personal account (and vice versa: keep work data off a personal account if the organization's policy says so). (helper's inference)

#### A8. Claude Code: the same training choice, plus feedback commands that upload transcripts and plain-text copies on your own disk

- **What it says:** Claude Code on Free, Pro and Max follows the same training setting (5-year retention if on, 30 days if off); commercial users aren't trained on by default. Running `/feedback` (or `/bug`, `/share`) sends a copy of the conversation, including code, kept 5 years; in the feedback dialog you choose the current session only (the default) or also other sessions from the same project over the last 24 hours or 7 days. The "How is Claude doing this session?" rating records only the rating; a separate optional follow-up asks to upload the transcript, subagent transcripts and the session log, kept up to 6 months and not used for training. Known API key and token patterns are redacted before that upload, but source code, file contents and other conversation content go as they are. Claude Code keeps session transcripts on your computer in plain text under `~/.claude/projects/` for 30 days by default (`cleanupPeriodDays` changes it); transcripts of sessions started or last continued in Claude Desktop or Cowork are exempt from that limit by default. Usage metrics go to Anthropic and to third-party logging infrastructure; "Metrics never include your code, prompts, or file paths". Error reports go to a third-party error tracking service, with known patterns of secrets, file paths, email addresses and other personal information redacted first. Each can be switched off with environment variables (`DISABLE_TELEMETRY`, `DISABLE_ERROR_REPORTING`, `DISABLE_FEEDBACK_COMMAND`, or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` for all). Cloud sessions can be deleted, which removes their event data.
- **Source:** Data usage, https://code.claude.com/docs/en/data-usage, all sections (live doc, undated). Read 9 November 2026.
- **Kind:** Claude Code docs
- **Current?** Current.
- **Bears on:** Secrets in a coding project (API keys, passwords in config files) can end up in local transcripts and in any feedback you send; keep them out of files Claude reads, and think before running `/feedback` on such a session. (helper's inference)

#### A9. What you type about yourself or others can come back out, and you answer for what you put in and what Claude does

- **What it says:** The Privacy Policy says that if you include personal data in an input, "we will collect that information and it may be reproduced in your Outputs." Inputs include chats, coding sessions, agentic tasks and content from connected services; outputs can include actions (sending messages, changing files) depending on the permissions you grant. Some integrations keep access until you turn them off. The Consumer Terms say "You are responsible for all Inputs you submit to our Services and all Actions", that you must have the rights to share what you submit, that outputs may be wrong even when detailed, and that you should check them before relying on them. You must not share your login or make your account available to others; report unauthorized access to support@anthropic.com.
- **Source:** Privacy Policy (as A2), sections on Inputs and Outputs and connected services; Consumer Terms (as A3). Both read 9 November 2026.
- **Kind:** Legal policy and terms
- **Current?** Current.
- **Bears on:** Sharing a Claude login with a friend or family member breaks the terms and mixes your history, memory and settings with theirs. (helper's inference)

### B. Your controls: delete, export, share, incognito, memory

#### B1. Delete one chat, many chats, or the whole account; export first if you'll want anything back

- **What it says:** On the web, open a chat's three-dot menu (in the sidebar or "Chats and tasks") and choose Delete; for many, choose "Select", tick chats or "Select all", then Delete. On iOS, press and hold a chat; on Android, use the chat menu (Android also has bulk delete; the article lists none for iOS). Account deletion (Settings > Account on the web; Profile in the apps) is permanent: you lose conversations, projects and account information. Cancel any paid plan first and wait for the billing period to end; some accounts can only be deleted through support.
- **Source:** "Delete or rename a conversation" (as A4); "Delete your Claude account", https://support.claude.com/en/articles/9028421 ("Updated this week"). Both read 9 November 2026.
- **Kind:** Support articles
- **Current?** Current.
- **Bears on:** Deleting a chat removes the chat, not everything made from it: see B4 (memory), B3 (shared links) and B6 (artifacts in Personal Finance). (helper's inference)

#### B2. Export your data from Settings > Privacy, on web or desktop only

- **What it says:** Settings > Privacy > "Export data" emails a download link to your account address. The export holds your chats, projects, memory and account data, but not the original files you uploaded (and not yet a saved Personal Finance dashboard). The link expires 24 hours after it's made and may work only once. On Team and Enterprise, members can export their own chats only after an owner turns on "Allow members to export their own data". "It's not possible to run an export from Claude for iOS or Android."
- **Source:** "Export your Claude data", https://support.claude.com/en/articles/9450526-export-your-claude-data ("Updated this week"). Read 9 November 2026.
- **Kind:** Support article
- **Current?** Current.
- **Bears on:** Keep your own copies of uploaded source files; the export won't give them back. (helper's inference)

#### B3. Shared chats are snapshots that stay visible until you turn them off; check the list in Settings

- **What it says:** Sharing makes a snapshot of every message up to that point, including artifacts. Later messages stay private unless you share again, which updates the snapshot. Attached files and raw connector (MCP) data aren't shown, only the conversation and Claude's replies. With a public link, anyone with the link can view the chat snapshot. The newer default is sharing with specific people by email: "Invited people can view a snapshot of the chat but can't reply", see your name as sharer, and can't copy or continue it; forwarding the invite doesn't give anyone else access. To undo: switch the chat to private in the Share menu, remove people or "Turn off" the link, or review everything you've shared under Settings > Privacy > Shared chats. Deleting a chat shared with specific people removes the snapshot and stops the link. On Team and Enterprise, sharing stays inside the organization.
- **Source:** "Share and unshare chats", https://support.claude.com/en/articles/10593882-share-and-unshare-chats ("Updated yesterday"); "Share a chat with specific people", https://support.claude.com/en/articles/16762496-share-a-chat-with-specific-people (dated 4 September 2026). Both read 9 November 2026.
- **Kind:** Support articles
- **Current?** Current.
- **Bears on:** Before sharing a chat, scroll it for anything private earlier in the thread; the whole history up to that point goes, not just the answer you want to show. Sharing with named people beats a public link. (helper's inference)

#### B4. Memory: deleting a chat doesn't delete what Claude remembered from it

- **What it says:** The basics (where memory lives, pause, reset, per-chat "Memory off", sensitive topics left out by default) are in "The Claude app - surfaces, models and settings.md", E5, and `Files, memory and organization.md`, B1. New here: memory is on by default for Free, Pro, Max and Ultra on web, desktop and mobile. Deleting a conversation, including under a retention period, does not remove memory entries generated from it; you delete those yourself while memory is on. (In the legacy memory experience, deleted conversations were removed from memory synthesis.) To view or change memory, go to Settings > Your Claude (Settings > Memory in the older layout), choose "Manage" next to "Your memory", open a topic, then edit or Delete it. You can also tell Claude in a chat to remember, change or forget something; it applies from your next conversation. Memory is included in data exports. The nonprofit tutorial says the same about deletion: people can delete individual memories, but deleting a chat doesn't.
- **Source:** "Use Claude's chat search and memory to build on previous context", https://support.claude.com/en/articles/11817273 ("Updated this week"); nonprofit data-handling tutorial (as A7), Phase 3, "Memory". Both read 9 November 2026.
- **Kind:** Support article; Academy tutorial
- **Current?** Current.
- **Bears on:** After sharing something by mistake in a normal chat, check memory as well as deleting the chat (C6). For a one-off sensitive question, incognito or per-chat Memory off avoids the clean-up. (helper's inference)

#### B5. Incognito keeps a chat out of history, memory and training, but it isn't invisible

- **What it says:** Basics are in "The Claude app - surfaces, models and settings.md", E6. Points worth adding for privacy: incognito chats are still kept 30 days by default (longer under an Enterprise custom retention setting); on Team and Enterprise they are kept "for 30 days for safety" and appear in owner data exports and the Compliance API. They can't be reopened once closed or turned into regular chats, so save anything you need before closing.
- **Source:** "Use incognito chats" (as A7); "How long do you store my data?" (as A2). Both read 9 November 2026.
- **Kind:** Support and Privacy Center articles
- **Current?** Current.
- **Bears on:** Incognito protects you from your own future chats and from training, not from your organization's admins or from Anthropic's 30-day safety copy. (helper's inference)

#### B6. Health and money features have stricter rules, but shared links and artifacts can still leak figures

- **What it says:** Health records connector (HealthEx, for Pro, Max and Ultra users in the United States): the tutorial says "Chats that use the HealthEx integration are never used to train our models", that Claude pulls only the records needed for the question, that memory is designed not to reuse sensitive health data in later chats, and that you must consent to each other connector in a chat where health data is being discussed. Anthropic's Consumer Health Data Privacy Policy (effective 12 January 2026, for Washington and similar states) covers health data you provide or connect; you can revoke integrations in Settings and ask to see or delete such data. Personal Finance (linked bank accounts through Plaid; in beta on Pro, Max and Ultra, US only, not on Free, Team or Enterprise): "Personal Finance can only read your accounts." Chats in the Personal Finance hub aren't used for training; chats that used linked accounts aren't saved to memory and are left out of chat search and recaps. But a shared link of such a chat shows account figures, and an artifact made from it stays until you delete it, even if you delete the chat; unlinking a bank stops new reads but doesn't remove what Claude already said. Revoke at my.plaid.com or in Personal Finance.
- **Source:** "Using the HealthEx Connector in Claude", https://academy.claude.com/tutorials/using-the-healthex-connector-in-claude, "How does Claude protect my data privacy and safety?" (undated); Consumer Health Data Privacy Policy, https://anthropic.com/legal/consumer-health-data-privacy-policy (effective 12 January 2026); "Use Personal Finance in Claude", https://support.claude.com/en/articles/18185620-use-personal-finance-in-claude ("Updated this week"). All read 9 November 2026.
- **Kind:** Academy tutorial; legal policy; support article
- **Current?** Current.
- **Bears on:** The dedicated health and finance features are safer homes for that data than pasting statements or lab reports into an ordinary chat, which follows your normal training setting. (helper's inference)

### C. Deciding what to share, and what to do after a mistake

#### C1. Start from the goal and share only what it needs: "Don't share what you can't afford to lose."

- **What it says:** The AI Fluency for nonprofits privacy lesson says you can judge an AI tool like any other software (where data is stored, how long, who can access it), with one new question: does it train on your inputs? Training rarely means someone gets an exact copy, but patterns from your data could shape answers to others. Its worked example is a food bank analysing client surveys: work out what you actually need to learn (patterns across clients), notice that names and contact details aren't needed, and delete those columns; maybe zip codes are needed for geographic analysis and everything else can go. Its takeaways: remove identifying information, choose tools whose protections match the data, and often you get the full benefit without sharing anything sensitive. The small-business lesson adds: strip customer names, addresses and contact info before uploading, "even if you're using a tool with strong privacy protections", and break the task down to see what the AI needs versus what you include out of habit.
- **Source:** "Understanding privacy and data", AI Fluency for nonprofits, https://academy.claude.com/courses/ai-fluency-for-nonprofits/understanding-privacy-and-data (undated); "Transparent AI use", AI Fluency for small businesses, https://academy.claude.com/courses/ai-fluency-for-small-businesses/using-data-with-ai (undated). Both read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current.
- **Bears on:** For a school or personal project the same move works: a question about a family conflict, a medical worry or a friend's situation usually works just as well with names, places and dates removed. (helper's inference)

#### C2. Match the tool and plan to the data, and read the terms, using Claude to help

- **What it says:** The nonprofit lesson says tools and plans differ: some train on data, some don't, most delete chats after a period. The safest AI, it says, doesn't train on user data and has very short retention, usually 30 days or less, or zero data retention for the most sensitive work; simple brainstorming often doesn't need that. Anthropic's data policies are at privacy.claude.com (also privacy.anthropic.com) and trust.anthropic.com, and settings, including the training opt-out, are in the app; a provider without such pages is a red flag. It suggests pasting a tool's terms and privacy policy into a chat and asking questions, asking for citations so you can check the original text. Its second takeaway: the free tool you brainstorm with isn't the same as a paid account with strict data protection.
- **Source:** "Understanding privacy and data" (as C1), video transcript and "A note on Claude's privacy settings". Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current.
- **Bears on:** On a personal plan the "match the tool" choice is mostly settings: training off, incognito for one-off sensitive questions, and no connectors you don't need. (helper's inference)

#### C3. How to de-identify a document, step by step

- **What it says:** The nonprofit lesson's "data hygiene" exercise: replace names with generic labels (Person A, Donor 1); remove or generalise locations that aren't essential; strip contact details entirely; ask whether exact amounts could be ranges. Then test: did removing details limit the help, what extra context did you have to add, and are you comfortable with what you shared? Its first exercise asks, for a document, which fields identify people, which are essential to the analysis, which can go, and what the worst case would be if it were exposed. The small-business lesson's version (the only one of the two that says to work on a copy): copy the document, mark what you wouldn't want outside the business (names, contacts, payment details, proprietary prices), replace names with "Customer A / Vendor X", and drop exact figures that aren't needed.
- **Source:** "Understanding privacy and data" (as C1), Exercises; "Transparent AI use" (as C1), Exercises. Read 9 November 2026.
- **Kind:** Academy course lessons (exercises)
- **Current?** Current.
- **Bears on:** Work on a copy, never the original, so nothing is lost if the cleaned version is too thin. (helper's inference, matching the small-business lesson's exercise)

#### C4. A quick test for borderline data, and categories to keep out

- **What it says:** The nonprofit data-handling tutorial gives one question anyone can apply: would I be comfortable if a colleague saw this in a shared project? If not, leave it out or strip the identifying details first. It treats health and disability details, and immigration status, as data to keep out unless the organization has a HIPAA-ready Enterprise setup. Its sample policy asks people to leave out names and identifiers when the task doesn't need them and to have a person review anything before it goes out or is used to decide about someone. The help article in A5 names financial account numbers, medical records, passwords and confidential documents.
- **Source:** Nonprofit data-handling tutorial (as A7), "What this means for donor, client and health data" and Phase 2; "Who can view my conversations?" (as A5). Both read 9 November 2026.
- **Kind:** Academy tutorial; support article
- **Current?** Current.
- **Bears on:** For personal use the colleague test becomes: would I be comfortable if this chat were shared or leaked? (helper's inference)

#### C5. Other people's data (classmates, family, friends): you need the right to share it, and the safe default is to remove identifiers

- **What it says:** The Privacy Policy says you are responsible for having the rights or permissions needed when you upload files, connect services or ask Claude to act on information, and that inputs may contain other people's personal data. Anthropic's Non-User Privacy Policy (effective 8 July 2026) covers people who aren't users but whose data turns up, including in user inputs that are sent as feedback, flagged, or used under a training opt-in; they can ask to see, correct or delete data by emailing privacy@anthropic.com, though training-data requests are hard to carry out. The K-12 educators' lesson shows the habit for other people's records: use only approved tools, strip names, ID numbers and demographic flags before uploading "even if you're using a tool with strong privacy protections", and never put IEP, 504 or disciplinary records into a general-purpose AI tool. The Chrome safety page says to avoid sites holding other people's personal information, and the built-in browser guidance (`Feature map - skills, plugins, connectors, artifacts and scheduling.md`, G2) strongly advises against other people's personal data.
- **Source:** Privacy Policy (as A2); Non-User Privacy Policy, https://anthropic.com/legal/non-user-privacy-policy (effective 8 July 2026); "Ethics & responsible AI use", AI Fluency for pK–12 educators, https://academy.claude.com/courses/ai-fluency-for-k-12-educators/ethics-responsible-use (undated); "Use Claude in Chrome safely", https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely ("Updated this week"). All read 9 November 2026.
- **Kind:** Legal policies; Academy course lesson (for teachers); support article
- **Current?** Current.
- **Bears on:** Anthropic has no page on a student sharing a classmate's or family member's details. Applying the pages above: describe the situation without names, don't paste others' private messages, grades or health details, and don't upload a group chat or shared document without the people in it knowing. (helper's inference)

#### C6. After sharing something by mistake: delete the chat, ask for deletion, and check the other copies

- **What it says:** The nonprofit lesson's three steps: first, delete the conversation; second, for sensitive cases, request deletion through the provider's process (for Claude, see privacy.claude.com); third, follow your organization's protocols and tell the right person. It compares this to a sensitive email sent to the wrong person. The small-business takeaway: act fast. The K-12 lesson says the same and adds following the district's incident response steps. The Privacy Policy says rights requests (access, deletion, correction, objection) go to privacy@anthropic.com or through Privacy Settings, and that correcting personal data in outputs may not always be possible.
- **Source:** "Understanding privacy and data" (as C1); "Transparent AI use" (as C1); "Ethics & responsible AI use" (as C5); Privacy Policy (as A2), "Your rights". All read 9 November 2026.
- **Kind:** Academy course lessons; legal policy
- **Current?** Current.
- **Bears on:** Deleting the chat isn't the whole clean-up. Also: delete any memory topic made from it (B4); unshare any link (B3); remember that a thumbs rating already sent, a safety flag, or a training run already under way follows its own rules (A3, A4); and if a password or key was shared, change it, since deletion doesn't make it secret again. (helper's inference)

### D. Prompt injection and safety when Claude acts for you

The 31 October and 9 November files already cover: treating outside text as data (`Building on the Claude Platform.md`, G5; `Designing AI systems and agents.md`, G2 and G3; `Hooks, permissions and hard rules.md`, finding 1); the Cowork safety lesson's folder, scope-creep and warning-sign advice (`Delegating and preparing tasks.md`, D2; `Feature map - skills, plugins, connectors, artifacts and scheduling.md`, G4); connector labels and trust (`Feature map`, D3); the built-in browser and computer use (`Feature map`, G2 and G3). Only what's new follows.

#### D1. Prompt injection, from the user's side: anything Claude reads can carry instructions, and attacks need two things at once

- **What it says:** Prompt injection is malicious instructions hidden in outside content (a web page, email, document or ad) that Claude reads during a real task, so it follows the attacker instead of you. Anthropic's examples: an email with hidden white text telling an agent to forward "confidential" messages to an outside address; an email summary carrying a fake instruction to transfer $1,000; hidden page text asking for bank statements. The Cowork safety article says that for an attack to work, "two things must be true at the same time": Claude reads content from outside your trust boundary, and Claude can take actions that could harm you. Limiting either makes attacks harder.
- **Source:** "Mitigating the risk of prompt injections in browser use", https://www.anthropic.com/research/prompt-injection-defenses (24 November 2025); "Use Claude Cowork safely", https://support.claude.com/en/articles/13364135-use-claude-cowork-safely ("Updated this week"); "Use Claude in Chrome safely" (as C5). All read 9 November 2026.
- **Kind:** Research post; support articles
- **Current?** Current.
- **Bears on:** The two-condition rule gives a plain test: when Claude reads untrusted things (the web, unknown emails, downloaded files), keep its power to act small (drafts only, no sending, approvals on); when it has power to act, keep what it reads trusted. (helper's inference)

#### D2. Defences are layered and improving, but Anthropic says the risk isn't zero

- **What it says:** Anthropic trains Claude with reinforcement learning to refuse injected instructions (even authoritative or urgent ones), scans untrusted content with classifiers, checks each action before it runs in automatic-approval modes, blocks some sites, and runs red teams. Its November 2025 post reported attack success of about 1% for Opus 4.5 with improved safeguards (1.4% on its chart) against an adaptive attacker, and says "No browser agent is immune to prompt injection"; it calls the problem far from solved. The Chrome safety page (current) says Claude Opus 4.8 is much more robust, with attack success under 0.08% in internal testing, and that "The risk is not zero." The Cowork article says the chance of an attack is still above zero and that you remain responsible for what Claude does for you (messages, purchases, data changes, scheduled actions, site terms).
- **Source:** Prompt-injection research post (as D1); "Use Claude in Chrome safely" (as C5); "Use Claude Cowork safely" (as D1). All read 9 November 2026.
- **Kind:** Research post; support articles
- **Current?** Current; the figures come from different tests and models (see "Where sources disagree").
- **Bears on:** Low rates per attempt still add up over many pages and many tasks, so the user-side habits in D3 to D6 still matter. (helper's inference)

#### D3. Claude in Chrome: a separate browser profile, nothing confidential on screen, and know what is always blocked

- **What it says:** Claude takes screenshots of the tabs it works in, so anything visible becomes part of the conversation, and it can't filter out sensitive content. Side-panel sessions are saved to history. Advice: start with trusted sites; avoid unfamiliar sites and user-generated content from unknown sources; use a separate browser profile without access to sensitive accounts such as banking, health care or government; don't open the extension while viewing confidential information; avoid managing money or investments; avoid sites with others' personal information; review proposed actions; stop if Claude discusses unrelated topics or visits unexpected sites. A password manager integration (1Password) lets Claude sign in without seeing the password. Whatever the permission mode, Claude asks before modifying permission settings, granting authorizations, entering potentially sensitive information into websites, or permanently deleting things (emptying trash, deleting emails, files or messages). Downloading files is a protected action that still needs approval even when you've chosen "Always allow actions on this site". In any mode, Claude may not make purchases or financial transactions, create accounts, handle card or ID data, download files from untrusted sources, give investment or financial advice, make trades, change system files, or follow instructions found in emails or web content. "Skip all approvals" is only for tasks where you trust everything involved. Revoke sites under the extension's Permissions page ("Your approved sites").
- **Source:** "Use Claude in Chrome safely" (as C5); "Claude in Chrome permissions guide", https://support.claude.com/en/articles/12902446 ("Updated yesterday"). Both read 9 November 2026.
- **Kind:** Support articles
- **Current?** Current. Chrome extension in beta on paid plans.
- **Bears on:** A dedicated browser profile for Claude, with only the logins a task needs, is the single setup step that limits most of what a hijacked task could reach. (helper's inference)

#### D4. Cowork: what the safety article adds beyond the existing notes

- **What it says:** Points not already in the files listed above: be cautious about connecting folders with financial documents, credentials or personal records, since Claude can read, write and (with permission) permanently delete them; connected folders are reachable from cloud sessions while the desktop app is open, and on a computer your organization manages, connecting folders makes them reachable from cloud sessions. With the Excel and PowerPoint add-ins, Claude can pass context between them, so avoid sensitive data there while Cowork is active. Local MCP servers and desktop extensions run with the same permissions as any program on your computer; plugins bundle skills, connectors and helpers, so installing one can widen what Claude can do a lot. Scheduled tasks run while you're away: start with low-risk ones such as summaries, avoid ones that touch sensitive files, send messages, buy things or are hard to undo, review past runs on the Scheduled page, and pause or delete unused ones. For computer use, block banking, health and dating apps. Choose "Manually approve" for sensitive files, accounts, sites, unfamiliar tools and hard-to-undo actions; in "Skip all approvals" nothing checks actions.
- **Source:** "Use Claude Cowork safely" (as D1). Read 9 November 2026.
- **Kind:** Support article
- **Current?** Current.
- **Bears on:** The scheduled-task advice applies to any recurring automation: make the first runs draft-only and check them before letting a task send or change anything. (helper's inference; matches the Cowork lesson's "Use scheduled tasks for drafts initially")

#### D5. Connectors: Claude sees only what you can see; retrieved data lives with the chat; revoke in two places

- **What it says:** Claude 101: once connected, Claude can search, read and sometimes act in a service; it can only reach data you can reach (connecting your work email doesn't open your CEO's inbox); you can toggle individual permissions and disconnect at any time; install connectors only from trusted sources. The Google Workspace article: Claude reads data only when a request needs it, and only the minimum; Gmail access is email and attachment metadata, not attachment contents; retrieved data is stored with its chat, encrypted, and deleted when the chat is deleted. "We do not train our models on your Gmail, Drive, or Calendar connector data", but on a consumer plan with training on, content you copy from those services, or Claude replies containing it, may be used. By default Claude asks before sending, replying to or forwarding email, and before sharing, moving or trashing Drive files (on Team and Enterprise, owners decide whether members can skip that). To revoke: disconnect in Customize > Connectors, and also remove Claude at myaccount.google.com/connections. The nonprofit tutorial names two exceptions to "Claude sees what you see", both set up on purpose: a custom connector built with one shared login reaches whatever that login can, and with enterprise-managed authorization IT authorizes a connector once for everyone.
- **Source:** "Connecting your tools", Claude 101, https://academy.claude.com/courses/claude-101/connecting-your-tools, "Security and permissions" (undated); "Use Google Workspace connectors", https://support.claude.com/en/articles/10166901-use-google-workspace-connectors ("Updated over a week ago"); nonprofit data-handling tutorial (as A7), question 6. All read 9 November 2026.
- **Kind:** Academy course lesson; support article; Academy tutorial
- **Current?** Current.
- **Bears on:** An email inbox is the riskiest connector for prompt injection, because anyone can put text in it. Read-and-draft use is much safer than letting Claude send. (helper's inference, from D1's two conditions)

#### D6. Warning signs, stopping, and reporting

- **What it says:** Stop a task at once if Claude starts discussing unrelated topics, tries to reach resources you didn't expect, or asks for sensitive information you didn't provide; report it through the in-app feedback button or the email in the Cowork article. Harmful or illegal content in outputs or shared chats can be reported with the "report" button on shared content or the content reporting form; safety issues go to the email in that article. Website owners can keep pages out of Claude's web search: remove the page, password-protect it, add a `noindex` tag, use robots.txt rules for images and videos, follow the linked instructions to block Anthropic's crawler, or email support with proof of domain ownership.
- **Source:** "Use Claude Cowork safely" (as D1), "Reporting suspicious behavior"; "Use Claude in Chrome safely" (as C5); "Report, block and remove content from Claude", https://support.claude.com/en/articles/7996906 (dated 4 September 2026). All read 9 November 2026.
- **Kind:** Support articles
- **Current?** Current.
- **Bears on:** The in-app feedback button sends the conversation (A3). That is fine for reporting a problem, but it's another reason to think before rating chats that hold private details. (helper's inference)

### E. Age and accounts (pointer only)

#### E1. Consumer Claude is 18+; see "Learning and schoolwork.md", A1 and A2

- **What it says:** The age rule, age assurance and the K-12 offerings are in "Learning and schoolwork.md", findings A1 and A2. One privacy-side addition: the current Privacy Policy says the services aren't directed to anyone under 18, that Anthropic doesn't knowingly collect data from children under 18 and has measures to detect and remove them, and that if you verify your age or identity it may collect ID details, photos or video (including facial geometry templates, which may count as biometric data in some places) and the result. Anyone who thinks a child has provided data can email privacy@anthropic.com.
- **Source:** Privacy Policy (as A2), sections on verification data and children. Read 9 November 2026.
- **Kind:** Legal policy
- **Current?** Current.
- **Bears on:** Nothing beyond the pointer.

## Where sources disagree

- **Opt-out or opt-in?** The Privacy Policy and Consumer Terms describe training as happening unless you opt out in account settings. The Privacy Center articles on training describe it the other way round: you choose to allow use of your chats, or otherwise explicitly opt in. The news post says users choose at sign-up without saying which way the switch starts. Either way, the setting in Settings > Privacy decides; check what yours says rather than assuming.
- **What the 30-day figure covers.** The 2025 news post (and, in its own words, the Claude Code data page) says people who don't allow training keep a 30-day retention period. The current consumer retention article gives 30 days only for removing deleted chats from the back end; otherwise it says data is kept as long as reasonably necessary and that you can delete chats at any time. No consumer page says how long chats you never delete are kept; only the nonprofit tutorial, for Team and Enterprise, says they stay until the person deletes them. The likely reading (helper's inference) is that 30 days is the back-end limit after deletion, not an automatic wipe of chats you keep.
- **Chrome and sensitive information.** The Chrome safety page lists inputting sensitive data among the things Claude is prohibited from. The permissions guide says entering "potentially sensitive information into websites" always needs your confirmation, implying it can happen with approval. Its separate blocked list names card and ID data.
- **Prompt-injection numbers.** The November 2025 research post gives about 1% (1.4% on the chart) for Opus 4.5 against an adaptive attacker; the current Chrome page gives under 0.08% for Opus 4.8 in internal testing. Different models, safeguards and tests; not comparable as a trend.
- **Privacy site names.** The nonprofit lesson's video names privacy.claude.com; its written note names privacy.anthropic.com. Both reach the Privacy Center.

## What first-party sources don't cover

- **Students sharing classmates' or family members' details.** Only general rules (Privacy Policy, Non-User Privacy Policy) and the teacher-facing K-12 lesson. Searched Academy: "student privacy classmates personal information AI responsible use"; "sensitive information privacy settings what to share with Claude".
- **What the "What does AI know about me?" video names as the four places.** The page text doesn't list them; the video wasn't readable here.
- **Withdrawing a thumbs rating** after it's sent. No page found.
- **Whether deleting a chat removes artifacts made in it**, in general. Only the Personal Finance article says such artifacts stay after the chat is deleted.
- **Whether public shared-chat links can be indexed by search engines.** The sharing article doesn't say.
- **Prompt injection in a plain chat with no tools** (pasting a suspicious email and asking for a summary). Pages discuss it for agents, browsers and connectors only. Searched Academy: "prompt injection hidden instructions web page email safety"; web: "support.claude.com web search fetch privacy prompt injection chat".
- **A consumer process for removing personal information about yourself from Claude's answers or training.** The reporting article doesn't describe one; the Privacy and Non-User policies point to privacy@anthropic.com and say training-data requests are hard to carry out.

## Sources

- What does AI know about me?, https://academy.claude.com/tutorials/what-does-ai-know-about-me (undated; page text only), read 9 November 2026
- Understanding privacy and data, AI Fluency for nonprofits, https://academy.claude.com/courses/ai-fluency-for-nonprofits/understanding-privacy-and-data (undated), read 9 November 2026
- Claude for Nonprofits: Data handling and your AI use policy, https://academy.claude.com/tutorials/claude-for-nonprofits-data-handling-and-your-ai-use-policy (undated), read 9 November 2026
- Transparent AI use, AI Fluency for small businesses, https://academy.claude.com/courses/ai-fluency-for-small-businesses/using-data-with-ai (undated), read 9 November 2026
- Ethics & responsible AI use, AI Fluency for pK–12 educators, https://academy.claude.com/courses/ai-fluency-for-k-12-educators/ethics-responsible-use (undated), read 9 November 2026
- Connecting your tools, Claude 101, https://academy.claude.com/courses/claude-101/connecting-your-tools (undated), read 9 November 2026
- Best practices for working safely, Introduction to Claude Cowork, https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model (undated), read 9 November 2026 (checked for overlap; quoted once in D4)
- Using the HealthEx Connector in Claude, https://academy.claude.com/tutorials/using-the-healthex-connector-in-claude (undated), read 9 November 2026
- How do I change my model improvement privacy settings?, https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings (dated 3 August 2026), read 9 November 2026
- How long do you store my data?, https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data (dated 1 July 2026), read 9 November 2026
- Is my data used for model training?, https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training (dated 16 March 2026), read 9 November 2026
- How does Anthropic use personal data in model training?, https://privacy.claude.com/en/articles/10023555-how-does-anthropic-use-personal-data-in-model-training (dated 16 March 2026), read 9 November 2026
- How does Anthropic protect the personal data of Claude users?, https://privacy.claude.com/en/articles/10458704-how-does-anthropic-protect-the-personal-data-of-claude-users (dated 16 March 2026), read 9 November 2026
- I would like to input sensitive data into my chats with Claude. Who can view my conversations?, https://support.claude.com/en/articles/8325621 ("Updated over a week ago"), read 9 November 2026
- Delete or rename a conversation, https://support.claude.com/en/articles/8230524-delete-or-rename-a-conversation (dated 10 August 2026), read 9 November 2026
- Delete your Claude account, https://support.claude.com/en/articles/9028421 ("Updated this week"), read 9 November 2026
- Export your Claude data, https://support.claude.com/en/articles/9450526-export-your-claude-data ("Updated this week"), read 9 November 2026
- Share and unshare chats, https://support.claude.com/en/articles/10593882-share-and-unshare-chats ("Updated yesterday"), read 9 November 2026
- Share a chat with specific people, https://support.claude.com/en/articles/16762496-share-a-chat-with-specific-people (dated 4 September 2026), read 9 November 2026
- Use Claude's chat search and memory to build on previous context, https://support.claude.com/en/articles/11817273 ("Updated this week"), read 9 November 2026
- Use incognito chats, https://support.claude.com/en/articles/12260368-use-incognito-chats ("Updated over a week ago"), read 9 November 2026
- Use Personal Finance in Claude, https://support.claude.com/en/articles/18185620-use-personal-finance-in-claude ("Updated this week"), read 9 November 2026
- Use Claude Cowork safely, https://support.claude.com/en/articles/13364135-use-claude-cowork-safely ("Updated this week"), read 9 November 2026
- Use Claude in Chrome safely, https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely ("Updated this week"), read 9 November 2026
- Claude in Chrome permissions guide, https://support.claude.com/en/articles/12902446 ("Updated yesterday"), read 9 November 2026
- Use Google Workspace connectors, https://support.claude.com/en/articles/10166901-use-google-workspace-connectors ("Updated over a week ago"), read 9 November 2026
- Report, block and remove content from Claude, https://support.claude.com/en/articles/7996906 (dated 4 September 2026), read 9 November 2026
- Data usage (Claude Code), https://code.claude.com/docs/en/data-usage (live doc, undated), read 9 November 2026
- Privacy Policy, https://www.anthropic.com/legal/privacy (effective 10 September 2026), read 9 November 2026
- Consumer Terms of Service, https://www.anthropic.com/legal/consumer-terms (effective 8 October 2025), read 9 November 2026
- Non-User Privacy Policy, https://anthropic.com/legal/non-user-privacy-policy (effective 8 July 2026), read 9 November 2026
- Consumer Health Data Privacy Policy, https://anthropic.com/legal/consumer-health-data-privacy-policy (effective 12 January 2026), read 9 November 2026
- Updates to Consumer Terms and Privacy Policy, https://www.anthropic.com/news/updates-to-our-consumer-terms (28 August 2025), read 9 November 2026
- Mitigating the risk of prompt injections in browser use, https://www.anthropic.com/research/prompt-injection-defenses (24 November 2025), read 9 November 2026
