# Privacy, data and safety

This file covers what Anthropic says a person should know to keep their data, and themselves, safe when using Claude: what happens to what you type and upload (model training and the setting that controls it, how long chats are kept, who at Anthropic can see them, what feedback buttons send), the controls you have (deleting, exporting, sharing, incognito, memory), how to decide what to share at all (removing identifying details, matching the tool to how sensitive the data is, other people's data, what to do after a mistake), and prompt injection and the safety advice for Claude in Chrome, Cowork and connectors. It matters for any project, school, personal or coding, because the same few habits apply everywhere: share only what the task needs, know which settings are on, and treat anything Claude reads from outside (a web page, an email, a file) as possible trouble. Age and account rules are covered in "Learning and schoolwork.md" (finding A1); incognito and memory basics are in "The Claude app - surfaces, models and settings.md" (E5, E6); this file adds only what those don't say.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Findings were added and rechecked on 28 December 2026.

## In short
As of 2026-12-28.

1. **Look at one setting first, and don't rate private chats.** Settings > Privacy decides whether your chats help train future models, on Free, Pro, Max and Ultra alike. Turning it off can't pull your data out of training that has already started. A thumbs up or down sends the whole conversation to Anthropic, which keeps it up to 5 years, even with training off. (A2, A3, A4, A8)
2. **Share only what the task needs.** Work from a copy, swap names for "Person A", and leave out passwords and account numbers. Do the same with other people's details. (C1, C3, C5)
3. **Deleting a chat isn't the whole clean-up.** It normally leaves Anthropic's systems within 30 days (flagged chats and feedback are kept longer), but memories made from it stay. Delete those too, and change any password you pasted. (A4, B4, C6)
4. **For a one-off sensitive question, use an incognito chat.** It stays out of your history, memory and training, but is still kept for 30 days, and on a work account your employer can still get a copy. (A7, B5)
5. **Treat a work account as readable by your employer.** On Enterprise, if the company has switched on Anthropic's compliance tool, it can read whole Cowork sessions, and Claude Code sessions run on your own computer. Records of sessions on your computer are kept 6 years by default. In Slack, deleting a message doesn't remove it from Claude's own record. Keep personal matters in a personal account. (A7, A13, A14, F15)
6. **When Claude reads things from strangers, limit what it can do.** Web pages and emails can hide instructions. Set tools that send, share or delete to "Always ask", because in Auto mode Claude can send an email without asking you, unless an automated check flags it. (D1, D8, D9)
7. **Give Claude in Chrome its own browser profile, with only the logins a task needs.** It tries not to see passwords you type, but anything else on screen can end up in the chat. It may also click "send" or "submit" without asking, so tell it to show you first. (D3, D7, D13)
8. **When you disconnect an app, do it in two places:** in Claude, and in that service's own list of connected apps. Claude Duet also keeps what it learned until you delete its data. (D5, D10)
9. **Before you share a chat or close your account, check what goes with it.** A shared chat includes everything said up to that point, and an export lists your artifacts only as links, which stop working for you once the account is gone. (B3, B7, B8)
10. **For a company, check that "zero retention" or a health-privacy contract covers the exact product, model and login in use.** Both leave out whole products, such as Cowork in the cloud and Claude in Slack, and a developer's personal login falls outside a Claude Code deal. (F2, F7, F8, F12, F15)

## Contents

- Findings
  - A. What happens to what you share
  - B. Your controls: delete, export, share, incognito, memory
  - C. Deciding what to share, and what to do after a mistake
  - D. Prompt injection and safety when Claude acts for you
  - E. Age and accounts (pointer only)
  - F. Rules for businesses, developers and special programs
- Where sources disagree
- What first-party sources don't cover
- Sources

## Findings

### A. What happens to what you share

#### A1. Anthropic's simple map: some of what you share lasts one chat, some stays in the product, a little can reach further, and there is usually a setting for each
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: privacy, claude-app, memory

- **What it says:** The Academy tutorial "What does AI know about me?" is built around a video. Its page text says people tell AI things they wouldn't broadcast (medical questions, money worries, nervous emails), and that your information can end up in four places. Some lasts only as long as the conversation, some persists inside the product, and a little could reach further. At every point there's usually a setting that puts you in control. The page text doesn't name the four places; the video does, and it couldn't be read here.
- **Source:** "What does AI know about me?", https://academy.claude.com/tutorials/what-does-ai-know-about-me (undated). Read 9 November 2026 (page text only; the video was not watched).
- **Kind:** Academy tutorial
- **Current?** Current. **28 December 2026:** The page now carries the video's transcript, which names the four places; they are in A10.
- **Bears on:** A useful way to sort the rest of this file: the chat itself (section B), what the product keeps such as history and memory (B), and what can leave your account through training, feedback, sharing or connected services (A2 to A7, B3). (helper's inference)

#### A2. On Free, Pro and Max, training on your chats is a setting you choose; turning it off stops future use but not use already under way
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-08-03 | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-app, claude-code

- **What it says:** Since the 28 August 2025 update to the Consumer Terms and Privacy Policy, people on Free, Pro and Max (and Claude Code used from those accounts) choose whether their chats and coding sessions are used to train future models. New users chose at sign-up; existing users got a pop-up and had to choose by 8 October 2025. The setting is in Settings > Privacy (on desktop, web and mobile), labelled "Help Improve our AI models" in the help article. It applies to new or resumed chats. Turning it off means new chats and coding sessions, and previously stored ones, won't be used in future training. Data already in a training run that has started, or in a model already trained, stays there. Deleted chats aren't used for future training either way. The Privacy Policy and Consumer Terms state the rule as training unless you opt out through account settings.
- **Source:** "How do I change my model improvement privacy settings?", https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings (dated 3 August 2026); "Updates to Consumer Terms and Privacy Policy", https://www.anthropic.com/news/updates-to-our-consumer-terms (28 August 2025); "How long do you store my data?", https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data (dated 1 July 2026); Privacy Policy, https://www.anthropic.com/legal/privacy (effective 10 September 2026). All read 9 November 2026.
- **Kind:** Privacy Center articles; news post; legal policy
- **Current?** Current. The news post is from 2025, but the 2026 help articles say the same thing. **28 December 2026:** Ultra is now covered too: the Claude Code data page and the incognito article both list it with Free, Pro and Max under the same training choice. The Privacy Policy has a newer edition, effective 10 December 2026, with the same opt-out rule.
- **Plans:** The training articles (A2 to A6) name only Free, Pro and Max. Newer support pages list Ultra among the consumer plans too (for example "Who can view my conversations?", the Google Workspace connector article, memory, export, account deletion, Personal Finance and HealthEx). No page found states the training rules for Ultra directly, so this file doesn't extend them to it. **28 December 2026:** No longer true: the Claude Code data page now states the training choice for Ultra as well.
- **Bears on:** Check this setting once, early, on any account you use for sensitive work; it is the single biggest privacy choice on a personal plan. (helper's inference)

#### A3. Even with training off, three routes still send a chat onward: thumbs feedback, a safety flag, and programs you join
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-03-16 | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-app

- **What it says:** The training article lists when consumer chats are used, including to improve models: you turned the training setting on; the conversation was flagged for safety review (then it may be used to improve detection and enforcement of the Usage Policy, including training models for the safeguards team); or you opted in some other way, such as the Trusted Tester Program. Feedback is its own route. A thumbs up or down stores the whole related conversation in a secured back end for up to 5 years, separated from your user ID (such as your email) before use. It may be used for analysis, research and training where the law permits, and it isn't combined with your other chats. The Consumer Terms say rating an output stores the related conversation as feedback, and that giving feedback is optional. The Privacy Policy repeats both exceptions to the opt-out: a safety flag, or material you explicitly report to Anthropic.
- **Source:** "Is my data used for model training?", https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training (dated 16 March 2026); Consumer Terms of Service, https://www.anthropic.com/legal/consumer-terms (effective 8 October 2025), sections on Materials and Feedback; Privacy Policy (as A2). All read 9 November 2026.
- **Kind:** Privacy Center article; legal terms and policy
- **Current?** Current. **28 December 2026:** The article, the Consumer Terms and the 10 December 2026 Privacy Policy all still say this.
- **Find on page:** "in our secured back-end for up to 5 years"
- **Bears on:** The thumbs buttons are not a neutral "like": clicking one on a chat full of private details sends that whole chat to Anthropic for five years, whatever the training setting. On sensitive chats, give feedback in words in the chat instead, or not at all. (helper's inference)

#### A4. How long things are kept: deleted chats leave the back end within 30 days; training data up to 5 years; flagged content up to 2 years
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-07-01 | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-app, claude-code, memory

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
- **Current?** Current. See "Where sources disagree" on what the 30-day figure covers. **28 December 2026:** The quoted words are on the retention article (dated 1 July 2026), and the 10 December 2026 Privacy Policy repeats the 30 days after deletion. Claude Duet keeps its own data, which is deleted separately (D10).
- **Bears on:** Deleting a chat is real but not instant everywhere: allow 30 days, and know that copies already sent as feedback or flagged follow their own clocks. (helper's inference)

#### A5. Who at Anthropic can read your chats: by default no one, with named exceptions
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-03-16 | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-app

- **What it says:** For consumer accounts, data is encrypted in transit and at rest, and the Privacy Center says "By default, Anthropic employees cannot access your conversations unless" you share it as feedback, or a review is needed to enforce the Usage Policy (then only designated Trust and Safety staff, on a need-to-know basis). A separate help article adds that if you allow training, access is limited to a small number of staff working on model training, after the link to your user ID is removed and sensitive data is filtered or obscured. That article also recommends being thoughtful about sharing highly sensitive details, naming financial details (such as social security, card or bank numbers), medical records, passwords and logins, and confidential documents.
- **Source:** "How does Anthropic protect the personal data of Claude users?", https://privacy.claude.com/en/articles/10458704-how-does-anthropic-protect-the-personal-data-of-claude-users (dated 16 March 2026); "I would like to input sensitive data into my chats with Claude. Who can view my conversations?", https://support.claude.com/en/articles/8325621 ("Updated over a week ago"). Both read 9 November 2026.
- **Kind:** Privacy Center and support articles
- **Current?** Current. **28 December 2026:** Both articles still say this; the one on sensitive data is now dated 30 October 2026 and names Ultra as well.
- **Bears on:** The list of things to be careful with (account numbers, medical records, passwords, confidential documents) is Anthropic's own; passwords and full account numbers almost never help a task, so they are the easiest to leave out. (helper's inference)

#### A6. When chats are used for training: the whole conversation goes in, raw connector content doesn't, sensitive data is filtered, and nothing is sold
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-03-16 | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-app, connectors, browsers

- **What it says:** When a chat is used, training data can include the whole related conversation plus custom styles, conversation preferences and data from Claude in Chrome. Raw content from connectors (such as Google Drive or MCP servers) is left out, unless you copy it into the chat. Anthropic says it uses tools from its privacy-preserving research to filter or obscure sensitive data, separates opted-in chats from your user ID, and trains Claude not to repeat private information. It says the data is not used to contact people, build profiles, market to them, or sell to third parties: "Your data is used solely to make Claude better for everyone". The news post says the same about selling.
- **Source:** "Is my data used for model training?" (as A3); "How does Anthropic use personal data in model training?", https://privacy.claude.com/en/articles/10023555-how-does-anthropic-use-personal-data-in-model-training (dated 16 March 2026); news post (as A2). All read 9 November 2026.
- **Kind:** Privacy Center articles; news post
- **Current?** Current. **28 December 2026:** Both articles are unchanged and still say this.
- **Bears on:** Pasting a connected document's text into the chat changes its status: connector reads are excluded from training, but pasted text is part of the conversation. If training is on, prefer letting Claude read through the connector. (helper's inference)

#### A7. Work plans (Team and Enterprise) follow different rules, and an organization's admins can see more than you might expect
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, business, claude-app, cowork | see: A13, A14, B7

- **What it says:** The 2025 consumer change does not apply to Claude for Work (Team and Enterprise), Claude Gov, Claude for Education or the API (news post). The details that follow come from the nonprofit tutorial and cover Team and Enterprise only; no page here describes Claude for Education's admin access. On Team and Enterprise, conversations, files and connected data aren't used for training by default, but thumbs feedback still submits the conversation unless an Owner turns the "Rate chats" setting off. Colleagues see a chat only if you share it, and admins can't browse chats in the app, but the Primary Owner can export every conversation, and, on Enterprise, the Compliance API and custom roles can reach content too. Memory is private to each person but included in organization exports. Incognito chats on these plans are kept 30 days for safety (longer under the organization's retention) and appear in owner exports (and, on Enterprise, in the Compliance API). The Consumer Terms add that if your account is linked to an employer's or organization's enterprise account, its administrator may be able to monitor it and see your materials.
- **Source:** "Claude for Nonprofits: Data handling and your AI use policy", https://academy.claude.com/tutorials/claude-for-nonprofits-data-handling-and-your-ai-use-policy, Phase 1 questions 2 to 4 and Phase 3 (undated); news post (as A2); "Use incognito chats", https://support.claude.com/en/articles/12260368-use-incognito-chats ("Updated over a week ago"); Consumer Terms (as A3). All read 9 November 2026.
- **Kind:** Academy tutorial; news post; support article; legal terms
- **Current?** Current. **28 December 2026:** The rules on training, exports and incognito still hold, but it leaves out how much an Enterprise employer can now read: whole Cowork and Claude Code sessions (A13) and prompts checked as you send them (A14). Sharing can also now reach outside the organization if an admin allows it (B7).
- **Find on page:** "Primary Owner can run the organization-wide data export"
- **Bears on:** On a school or work account, assume the organization can read what you write there, and keep personal matters on a personal account (and vice versa: keep work data off a personal account if the organization's policy says so). (helper's inference)

#### A8. Claude Code: the same training choice, plus feedback commands that upload transcripts and plain-text copies on your own disk
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-code

- **What it says:** Claude Code on Free, Pro and Max follows the same training setting (5-year retention if on, 30 days if off); commercial users aren't trained on by default. Running `/feedback` (or `/bug`, `/share`) sends a copy of the conversation, including code, kept 5 years; in the feedback dialog you choose the current session only (the default) or also other sessions from the same project over the last 24 hours or 7 days. The "How is Claude doing this session?" rating records only the rating; a separate optional follow-up asks to upload the transcript, subagent transcripts and the session log, kept up to 6 months and not used for training. Known API key and token patterns are redacted before that upload, but source code, file contents and other conversation content go as they are. Claude Code keeps session transcripts on your computer in plain text under `~/.claude/projects/` for 30 days by default (`cleanupPeriodDays` changes it); transcripts of sessions started or last continued in Claude Desktop or Cowork are exempt from that limit by default. Usage metrics go to Anthropic and to third-party logging infrastructure; "Metrics never include your code, prompts, or file paths". Error reports go to a third-party error tracking service, with known patterns of secrets, file paths, email addresses and other personal information redacted first. Each can be switched off with environment variables (`DISABLE_TELEMETRY`, `DISABLE_ERROR_REPORTING`, `DISABLE_FEEDBACK_COMMAND`, or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` for all). Cloud sessions can be deleted, which removes their event data.
- **Source:** Data usage, https://code.claude.com/docs/en/data-usage, all sections (live doc, undated). Read 9 November 2026.
- **Kind:** Claude Code docs
- **Current?** Current. **28 December 2026:** All of it is still on the page, which now names Ultra as well. New: you can ask Anthropic to delete its copies of sessions you ran on your own computer (A12).
- **Bears on:** Secrets in a coding project (API keys, passwords in config files) can end up in local transcripts and in any feedback you send; keep them out of files Claude reads, and think before running `/feedback` on such a session. (helper's inference)

#### A9. What you type about yourself or others can come back out, and you answer for what you put in and what Claude does
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-10 | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-app, agents

- **What it says:** The Privacy Policy says that if you include personal data in an input, "we will collect that information and it may be reproduced in your Outputs." Inputs include chats, coding sessions, agentic tasks and content from connected services; outputs can include actions (sending messages, changing files) depending on the permissions you grant. Some integrations keep access until you turn them off. The Consumer Terms say "You are responsible for all Inputs you submit to our Services and all Actions", that you must have the rights to share what you submit, that outputs may be wrong even when detailed, and that you should check them before relying on them. You must not share your login or make your account available to others; report unauthorized access to support@anthropic.com.
- **Source:** Privacy Policy (as A2), sections on Inputs and Outputs and connected services; Consumer Terms (as A3). Both read 9 November 2026.
- **Kind:** Legal policy and terms
- **Current?** Current. **28 December 2026:** The quoted sentence is word for word in the 10 December 2026 edition of the Privacy Policy, and the Consumer Terms are still those of 8 October 2025.
- **Bears on:** Sharing a Claude login with a friend or family member breaks the terms and mixes your history, memory and settings with theirs. (helper's inference)

#### A10. What you tell an AI can be used in four ways: in the chat itself, in saved memory, in the company's own systems, and in training future models
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: privacy, memory, claude-app
- **What it says:** Anthropic's short video follows one detail (your partner likes hiking) after you close the chat. The model alone forgets it. Saved memory may bring it up next week, and you can usually edit, clear or switch that off. The company may keep it to run the service, review safety, fix bugs, do research or, at some companies, serve ads, so check its privacy policy. It may also help train later models, where many companies let you opt out. The advice: spend a few minutes in your settings, swap in placeholders for details you'd rather not share, and look at business plans for confidential work.
- **Source:** What does AI know about me?, https://academy.claude.com/tutorials/what-does-ai-know-about-me. Read the transcript.
- **Kind:** documented. Anthropic teaching material about AI products in general, not a statement of what Claude does at each step.
- **Current?** Yes. Completes A1, which could not read the video. For Claude's own rules see A2 to A6.
- **Find on page:** "The fourth use is training future models"

#### A11. The Privacy Policy changed on 10 December 2026: dictation audio is deleted once transcribed unless you choose to share it, and it says automated systems may review your activity across chats
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-10 | checked: 2026-12-28 | shelf: 120d | about: privacy, speech, monitoring, claude-app
- **What it says:** When you dictate, your speech becomes text and the recording is deleted by default. You can choose to share recordings and voice chat data to improve Anthropic's models; that is off unless you turn it on. The policy also says some products may let you make a profile others can see, depending on your settings, and that automated systems, including AI models, may look across your conversations and account for potential harm.
- **Source:** Privacy Policy, https://www.anthropic.com/legal/privacy (effective 10 December 2026), sections 1 to 3; Updates to our Privacy Policy, https://privacy.claude.com/en/articles/10301952-updates-to-our-privacy-policy, the December summary.
- **Kind:** documented. Anthropic's own policy and summary.
- **Current?** Yes. The older edition was not compared line by line, so the sentence on automated review may not be new, though the summary does say detail was added on keeping the services safe. The rules on training (A2, A3) are the same.
- **Find on page:** "Audio sharing is off unless you turn it on"; "Dictation audio is deleted after transcription by default"

#### A12. You can ask Anthropic to delete its copies of Claude Code sessions you ran on your own computer
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-code
- **What it says:** On claude.ai, search Settings for "Delete sessions stored by Anthropic" and select Delete. It covers sessions you ran on your computer while signed in with your claude.ai account. It can also remove your Remote Control sessions from claude.ai/code; delete any that remain there by hand, as with cloud sessions. The plain-text copies on your own disk are separate (A8).
- **Source:** Data usage, https://code.claude.com/docs/en/data-usage, "Data retention". Read in full.
- **Kind:** documented. Anthropic's Claude Code docs.
- **Current?** Yes. Not in A8, which mentions deleting cloud sessions only.
- **Find on page:** "delete its copies of the sessions you ran on your computer"

#### A13. On a work Enterprise account, the employer's compliance staff can read whole Cowork sessions, and Claude Code sessions run on your computer; records of sessions on your computer are kept 6 years by default
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, business, claude-code, cowork, browsers
- **What it says:** If the organization has the Compliance API on, Anthropic records each conversation from people signed in with their Enterprise account, even when Claude is working on their own computer. That includes prompts, answers, tool use and text from files Claude read. Anthropic calls coverage stable for Cowork, Claude Code and the Microsoft 365 add-ins, and still in beta for the Google add-ins, Claude in Chrome and others. The 6 years apply to sessions on people's own computers, and give way to the organization's own limit, shorter or longer, if it has set one (30 days in organizations set up for US health-privacy rules). Cowork sessions that ran in the cloud can be read too and have no default time limit, but are gone once deleted. Claude Code sessions that ran in the cloud are mostly not included. Deleting a conversation inside an Office or Google add-in does not remove it from this record. Not shown to the employer: Claude's private thinking, files the session never sent, and sessions under zero data retention.
- **Source:** Retrieve session transcripts, https://platform.claude.com/docs/en/manage-claude/compliance-sessions, "Endpoint families and coverage", "Sessions on users' machines" and "Retention and deletion". Those sections read; code examples skipped.
- **Kind:** documented. Anthropic's docs for administrators.
- **Current?** Yes. Goes well past A7. Personal plans are not part of this. Ordinary incognito chats on Enterprise are open to the same compliance tool (A7).
- **Find on page:** "Captured local session content is stored for 6 years"; "have no default retention period"

#### A14. A work Enterprise account can also check your prompts as you send them, stop labeled files reaching Claude, and block your personal account on a work computer
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-09 | checked: 2026-12-28 | shelf: 120d | about: privacy, business, security, claude-app, cowork
- **What it says:** "Inference hooks", generally available as of 5 November 2026, let a company pass prompts and tool use in supported Claude products through its own data-protection software for a check. Admins can also block personal Claude accounts in the desktop app on computers they manage. Since 9 December they can choose Microsoft sensitivity labels whose files and emails Claude won't act on in the Microsoft 365 connector and Office add-ins; checking files uploaded to chats is in beta.
- **Source:** More visibility and control over Claude Enterprise for security teams, https://claude.com/resources/articles/claude-enterprise-security-updates (5 November 2026); Claude Enterprise supports Microsoft Purview sensitivity labels, https://claude.com/resources/articles/microsoft-purview-sensitivity-labels (9 December 2026). Both read in full.
- **Kind:** documented. Product announcements by the seller, which says label blocking doesn't cover all files or places.
- **Current?** Yes. Managing desktop app settings and checking uploaded files are in beta. Team leads may also be able to run reports on a sample of chats: `The Claude app - surfaces, models and settings.md`, E13.
- **Find on page:** "blocking personal and other outside Claude accounts in Claude Desktop on managed computers"; "act on files and email that have them"

#### A15. Automated checks read chats as they happen, and can add hidden instructions to Claude or stop its reply
- **Track:** status: current | by: Anthropic (Safeguards team) | from: anthropic | published: 2025-08-12 | checked: 2026-12-28 | shelf: 120d | about: monitoring, privacy, misuse, claude-app, api
- **What it says:** Claude models set up as classifiers (programs that sort text) watch for particular kinds of rule-breaking. If one thinks someone may be trying to make spam or malware, Anthropic can add instructions to Claude's system prompt, the text that sets how it behaves, to steer the answer. In "a narrow set of cases" it can stop the reply. Repeated violations can bring a warning or, in severe cases, a closed account. For computer use and possible hacking, it also summarizes single exchanges and then studies the summaries, to spot trouble that shows only across an account.
- **Source:** Building safeguards for Claude, https://www.anthropic.com/news/building-safeguards-for-claude, "Real-time detection and enforcement" and "Ongoing monitoring and investigation". Both sections read.
- **Kind:** documented. Anthropic on its own systems, with no figures for how often it steers, stops or gets it wrong. The post doesn't say whether the user is told; "hidden" is my word for text the user didn't write.
- **Current?** Described in August 2025. The December 2026 Privacy Policy still says automated systems may look across conversations (A11), but whether steering works the same way today was not found. The summarizing method is in `How Anthropic aligns Claude.md`, D8.
- **Find on page:** "automatically add additional instructions to Claude’s system prompt"; "we use hierarchical summarization"

#### A16. Anthropic studies chats in bulk with a tool in which Claude does the reading, and its safety staff can trace a suspicious topic back to accounts
- **Track:** status: current | by: Anthropic (Societal Impacts team) | from: anthropic | published: 2024-12-12 | checked: 2026-12-28 | shelf: 365d | about: privacy, monitoring, claude-app, anthropic-company
- **What it says:** The tool was launched as Clio and renamed Anthropic Insights in August 2026. Claude pulls facts from each conversation, groups similar ones and describes each group, leaving out private details. Analysts see only the groups, and topics with too few users or conversations are hidden. Safety work goes further: approved trust and safety staff can follow a group that looks like rule-breaking to individual accounts. For safety investigations it also runs on some API traffic, but not for certain accounts, including trusted organizations with zero retention. Anthropic says it might miss some private information.
- **Source:** Clio: A system for privacy-preserving insights into real-world AI use, https://www.anthropic.com/research/clio, with its footnote. Read in full; the paper was not read.
- **Kind:** documented. Anthropic on its own system; its privacy tests are in the paper.
- **Current?** The name is current. The process and limits are as described in December 2024, when the results did not trigger automatic penalties "at this time"; whether that still holds was not found.
- **Find on page:** "now called Anthropic Insights"; "identify individual accounts for further review"; "for automated enforcement actions"

### B. Your controls: delete, export, share, incognito, memory

#### B1. Delete one chat, many chats, or the whole account; export first if you'll want anything back
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-app

- **What it says:** On the web, open a chat's three-dot menu (in the sidebar or "Chats and tasks") and choose Delete; for many, choose "Select", tick chats or "Select all", then Delete. On iOS, press and hold a chat; on Android, use the chat menu (Android also has bulk delete; the article lists none for iOS). Account deletion (Settings > Account on the web; Profile in the apps) is permanent: you lose conversations, projects and account information. Cancel any paid plan first and wait for the billing period to end; some accounts can only be deleted through support.
- **Source:** "Delete or rename a conversation" (as A4); "Delete your Claude account", https://support.claude.com/en/articles/9028421 ("Updated this week"). Both read 9 November 2026.
- **Kind:** Support articles
- **Current?** Current. **28 December 2026:** The steps still work, though some menus have moved. Two additions: Claude Duet data is deleted separately (D10), and artifacts need saving first because an export only links to them (B8).
- **Find on page:** "Deleting your account is permanent. You'll lose access"
- **Bears on:** Deleting a chat removes the chat, not everything made from it: see B4 (memory), B3 (shared links) and B6 (artifacts in Personal Finance). (helper's inference)

#### B2. Export your data from Settings > Privacy, on web or desktop only
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-app, artifacts

- **What it says:** Settings > Privacy > "Export data" emails a download link to your account address. The export holds your chats, projects, memory and account data, but not the original files you uploaded (and not yet a saved Personal Finance dashboard). The link expires 24 hours after it's made and may work only once. On Team and Enterprise, members can export their own chats only after an owner turns on "Allow members to export their own data". "It's not possible to run an export from Claude for iOS or Android."
- **Source:** "Export your Claude data", https://support.claude.com/en/articles/9450526-export-your-claude-data ("Updated this week"). Read 9 November 2026.
- **Kind:** Support article
- **Current?** Current. **28 December 2026:** Still right as far as it goes; the page now also says that artifacts come only as links (B8).
- **Bears on:** Keep your own copies of uploaded source files; the export won't give them back. (helper's inference)

#### B3. Shared chats are snapshots that stay visible until you turn them off; check the list in Settings
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-app, artifacts | see: B7

- **What it says:** Sharing makes a snapshot of every message up to that point, including artifacts. Later messages stay private unless you share again, which updates the snapshot. Attached files and raw connector (MCP) data aren't shown, only the conversation and Claude's replies. With a public link, anyone with the link can view the chat snapshot. The newer default is sharing with specific people by email: "Invited people can view a snapshot of the chat but can't reply", see your name as sharer, and can't copy or continue it; forwarding the invite doesn't give anyone else access. To undo: switch the chat to private in the Share menu, remove people or "Turn off" the link, or review everything you've shared under Settings > Privacy > Shared chats. Deleting a chat shared with specific people removes the snapshot and stops the link. On Team and Enterprise, sharing stays inside the organization.
- **Source:** "Share and unshare chats", https://support.claude.com/en/articles/10593882-share-and-unshare-chats ("Updated yesterday"); "Share a chat with specific people", https://support.claude.com/en/articles/16762496-share-a-chat-with-specific-people (dated 4 September 2026). Both read 9 November 2026.
- **Kind:** Support articles
- **Current?** Current. **28 December 2026:** The snapshot rule and the list in Settings still hold. What changed: some newer chats are shared as a separate copy, and Team and Enterprise admins can now allow sharing outside the organization. At work, colleagues may also be able to open a shared chat's files and continue it on their own (B7). The page now words the quoted line as "can't change it".
- **Bears on:** Before sharing a chat, scroll it for anything private earlier in the thread; the whole history up to that point goes, not just the answer you want to show. Sharing with named people beats a public link. (helper's inference)

#### B4. Memory: deleting a chat doesn't delete what Claude remembered from it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, privacy, claude-app

- **What it says:** The basics (where memory lives, pause, reset, per-chat "Memory off", sensitive topics left out by default) are in "The Claude app - surfaces, models and settings.md", E5, and `Files, memory and organization.md`, B1. New here: memory is on by default for Free, Pro, Max and Ultra on web, desktop and mobile. Deleting a conversation, including under a retention period, does not remove memory entries generated from it; you delete those yourself while memory is on. (In the legacy memory experience, deleted conversations were removed from memory synthesis.) To view or change memory, go to Settings > Your Claude (Settings > Memory in the older layout), choose "Manage" next to "Your memory", open a topic, then edit or Delete it. You can also tell Claude in a chat to remember, change or forget something; it applies from your next conversation. Memory is included in data exports. The nonprofit tutorial says the same about deletion: people can delete individual memories, but deleting a chat doesn't.
- **Source:** "Use Claude's chat search and memory to build on previous context", https://support.claude.com/en/articles/11817273 ("Updated this week"); nonprofit data-handling tutorial (as A7), Phase 3, "Memory". Both read 9 November 2026.
- **Kind:** Support article; Academy tutorial
- **Current?** Current. **28 December 2026:** The support page still says it. The reverse is also true: deleting a memory leaves it in chats that already used it (`Files, memory and organization.md`, B11).
- **Bears on:** After sharing something by mistake in a normal chat, check memory as well as deleting the chat (C6). For a one-off sensitive question, incognito or per-chat Memory off avoids the clean-up. (helper's inference)

#### B5. Incognito keeps a chat out of history, memory and training, but it isn't invisible
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, memory, claude-app

- **What it says:** Basics are in "The Claude app - surfaces, models and settings.md", E6. Points worth adding for privacy: incognito chats are still kept 30 days by default (longer under an Enterprise custom retention setting); on Team and Enterprise they are kept "for 30 days for safety" and appear in owner data exports and the Compliance API. They can't be reopened once closed or turned into regular chats, so save anything you need before closing.
- **Source:** "Use incognito chats" (as A7); "How long do you store my data?" (as A2). Both read 9 November 2026.
- **Kind:** Support and Privacy Center articles
- **Current?** Current. **28 December 2026:** The article still says all of this. It adds that Claude can still see your styles and personal preferences in an incognito chat.
- **Bears on:** Incognito protects you from your own future chats and from training, not from your organization's admins or from Anthropic's 30-day safety copy. (helper's inference)

#### B6. Health and money features have stricter rules, but shared links and artifacts can still leak figures
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, medicine, finance, connectors, artifacts

- **What it says:** Health records connector (HealthEx, for Pro, Max and Ultra users in the United States): the tutorial says "Chats that use the HealthEx integration are never used to train our models", that Claude pulls only the records needed for the question, that memory is designed not to reuse sensitive health data in later chats, and that you must consent to each other connector in a chat where health data is being discussed. Anthropic's Consumer Health Data Privacy Policy (effective 12 January 2026, for Washington and similar states) covers health data you provide or connect; you can revoke integrations in Settings and ask to see or delete such data. Personal Finance (linked bank accounts through Plaid; in beta on Pro, Max and Ultra, US only, not on Free, Team or Enterprise): "Personal Finance can only read your accounts." Chats in the Personal Finance hub aren't used for training; chats that used linked accounts aren't saved to memory and are left out of chat search and recaps. But a shared link of such a chat shows account figures, and an artifact made from it stays until you delete it, even if you delete the chat; unlinking a bank stops new reads but doesn't remove what Claude already said. Revoke at my.plaid.com or in Personal Finance.
- **Source:** "Using the HealthEx Connector in Claude", https://academy.claude.com/tutorials/using-the-healthex-connector-in-claude, "How does Claude protect my data privacy and safety?" (undated); Consumer Health Data Privacy Policy, https://anthropic.com/legal/consumer-health-data-privacy-policy (effective 12 January 2026); "Use Personal Finance in Claude", https://support.claude.com/en/articles/18185620-use-personal-finance-in-claude ("Updated this week"). All read 9 November 2026.
- **Kind:** Academy tutorial; legal policy; support article
- **Current?** Current. **28 December 2026:** All three pages still say this. The finance page now adds that Claude asks before publishing an artifact from such a chat, and that figures in an artifact are shown to everyone who opens it.
- **Bears on:** The dedicated health and finance features are safer homes for that data than pasting statements or lab reports into an ordinary chat, which follows your normal training setting. (helper's inference)

#### B7. Sharing some newer chats now makes a separate copy, and each copy has to be unshared; at work, an admin can let chats be shared outside the organization
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-app, artifacts, claude-code
- **What it says:** For some newer chats, "Share" creates a copy in your chat list and shares that. The copy drops files, images, artifact content and most tool results, but keeps most of the steps Claude took, with details such as commands and file names. Stop sharing from the copy itself or in Settings > Privacy. Deleting the original turns off its copies' links, though copies you changed stay in your list. On Team and Enterprise there are no public links, but an admin can turn on inviting outsiders by email (off by default), and colleagues may be able to open a shared chat's files and keep a copy. A shared Claude Code cloud session is different: people with the link also see later messages and what Claude's tools returned, until you stop sharing.
- **Source:** Share and unshare chats, https://support.claude.com/en/articles/10593882-share-and-unshare-chats; Share a chat with specific people, https://support.claude.com/en/articles/16762496-share-a-chat-with-specific-people. Both read in full.
- **Kind:** documented. Anthropic help pages.
- **Current?** Yes. Updates B3, which says sharing at work always stays inside the organization and that attached files are never included.
- **Find on page:** "first makes a copy of the chat in your chat list"; "Off by default. When it's on, members can invite anyone outside"

#### B8. A data export lists your artifacts only as links, so save copies of any you want before you delete your account
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, artifacts, claude-app
- **What it says:** The export has no artifact text, files or earlier versions (saved data is being removed too), only a list with a link to each, and you can't open those links once the account is gone. Open each artifact and download it instead, where that's offered; the download may leave out its saved data. Export before you close the account, because the export emailed at closing may miss some newer chats. Artifacts made in a chat before 16 September 2026 aren't in the list; their text is usually in the chat. Some newer chats arrive in a separate ZIP file, sometimes with long tool results shortened. On Pro, Max and Ultra the export does include Claude Duet chats, working notes and scheduled tasks, but not Duet's files.
- **Source:** Export your Claude data, https://support.claude.com/en/articles/9450526-export-your-claude-data, "Artifacts in your export"; Delete your Claude account, https://support.claude.com/en/articles/9028421. Both read in full.
- **Kind:** documented. Anthropic help pages.
- **Current?** Yes. Adds to B1 and B2.
- **Find on page:** "Exports list artifacts as links"; "save a separate copy of any artifact you want to keep"

### C. Deciding what to share, and what to do after a mistake

#### C1. Start from the goal and share only what it needs: "Don't share what you can't afford to lose."
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: privacy, ai-fluency

- **What it says:** The AI Fluency for nonprofits privacy lesson says you can judge an AI tool like any other software (where data is stored, how long, who can access it), with one new question: does it train on your inputs? Training rarely means someone gets an exact copy, but patterns from your data could shape answers to others. Its worked example is a food bank analysing client surveys: work out what you actually need to learn (patterns across clients), notice that names and contact details aren't needed, and delete those columns; maybe zip codes are needed for geographic analysis and everything else can go. Its takeaways: remove identifying information, choose tools whose protections match the data, and often you get the full benefit without sharing anything sensitive. The small-business lesson adds: strip customer names, addresses and contact info before uploading, "even if you're using a tool with strong privacy protections", and break the task down to see what the AI needs versus what you include out of habit.
- **Source:** "Understanding privacy and data", AI Fluency for nonprofits, https://academy.claude.com/courses/ai-fluency-for-nonprofits/understanding-privacy-and-data (undated); "Transparent AI use", AI Fluency for small businesses, https://academy.claude.com/courses/ai-fluency-for-small-businesses/using-data-with-ai (undated). Both read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current. **28 December 2026:** The takeaways are still on both pages (work back from your goal, strip what isn't needed). The small-business sentence quoted here is gone after a rewrite, and the food bank example is in a video that could not be opened again.
- **Bears on:** For a school or personal project the same move works: a question about a family conflict, a medical worry or a friend's situation usually works just as well with names, places and dates removed. (helper's inference)

#### C2. Match the tool and plan to the data, and read the terms, using Claude to help
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: privacy, ai-fluency, model-choice

- **What it says:** The nonprofit lesson says tools and plans differ: some train on data, some don't, most delete chats after a period. The safest AI, it says, doesn't train on user data and has very short retention, usually 30 days or less, or zero data retention for the most sensitive work; simple brainstorming often doesn't need that. Anthropic's data policies are at privacy.claude.com (also privacy.anthropic.com) and trust.anthropic.com, and settings, including the training opt-out, are in the app; a provider without such pages is a red flag. It suggests pasting a tool's terms and privacy policy into a chat and asking questions, asking for citations so you can check the original text. Its second takeaway: the free tool you brainstorm with isn't the same as a paid account with strict data protection.
- **Source:** "Understanding privacy and data" (as C1), video transcript and "A note on Claude's privacy settings". Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** The advice is still there. The lesson's note now gives privacy.claude.com and trust.anthropic.com, which settles an earlier mismatch: its note used to give privacy.anthropic.com.
- **Find on page:** "paid account with strict data retention policies"
- **Bears on:** On a personal plan the "match the tool" choice is mostly settings: training off, incognito for one-off sensitive questions, and no connectors you don't need. (helper's inference)

#### C3. How to de-identify a document, step by step
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: privacy, ai-fluency

- **What it says:** The nonprofit lesson's "data hygiene" exercise: replace names with generic labels (Person A, Donor 1); remove or generalise locations that aren't essential; strip contact details entirely; ask whether exact amounts could be ranges. Then test: did removing details limit the help, what extra context did you have to add, and are you comfortable with what you shared? Its first exercise asks, for a document, which fields identify people, which are essential to the analysis, which can go, and what the worst case would be if it were exposed. The small-business lesson's version (the only one of the two that says to work on a copy): copy the document, mark what you wouldn't want outside the business (names, contacts, payment details, proprietary prices), replace names with "Customer A / Vendor X", and drop exact figures that aren't needed.
- **Source:** "Understanding privacy and data" (as C1), Exercises; "Transparent AI use" (as C1), Exercises. Read 9 November 2026.
- **Kind:** Academy course lessons (exercises)
- **Current?** Current. **28 December 2026:** The exercises shown on both pages still say this; it does not depend on any model.
- **Bears on:** Work on a copy, never the original, so nothing is lost if the cleaned version is too thin. (helper's inference, matching the small-business lesson's exercise)

#### C4. A quick test for borderline data, and categories to keep out
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: privacy, business, ai-fluency

- **What it says:** The nonprofit data-handling tutorial gives one question anyone can apply: would I be comfortable if a colleague saw this in a shared project? If not, leave it out or strip the identifying details first. It treats health and disability details, and immigration status, as data to keep out unless the organization has a HIPAA-ready Enterprise setup. Its sample policy asks people to leave out names and identifiers when the task doesn't need them and to have a person review anything before it goes out or is used to decide about someone. The help article in A5 names financial account numbers, medical records, passwords and confidential documents.
- **Source:** Nonprofit data-handling tutorial (as A7), "What this means for donor, client and health data" and Phase 2; "Who can view my conversations?" (as A5). Both read 9 November 2026.
- **Kind:** Academy tutorial; support article
- **Current?** Current. **28 December 2026:** The colleague question and the categories to keep out are still in the tutorial.
- **Find on page:** "Passwords or private login credentials"
- **Bears on:** For personal use the colleague test becomes: would I be comfortable if this chat were shared or leaked? (helper's inference)

#### C5. Other people's data (classmates, family, friends): you need the right to share it, and the safe default is to remove identifiers
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-07-08 | checked: 2026-12-28 | shelf: 365d | about: privacy, education, children

- **What it says:** The Privacy Policy says you are responsible for having the rights or permissions needed when you upload files, connect services or ask Claude to act on information, and that inputs may contain other people's personal data. Anthropic's Non-User Privacy Policy (effective 8 July 2026) covers people who aren't users but whose data turns up, including in user inputs that are sent as feedback, flagged, or used under a training opt-in; they can ask to see, correct or delete data by emailing privacy@anthropic.com, though training-data requests are hard to carry out. The K-12 educators' lesson shows the habit for other people's records: use only approved tools, strip names, ID numbers and demographic flags before uploading "even if you're using a tool with strong privacy protections", and never put IEP, 504 or disciplinary records into a general-purpose AI tool. The Chrome safety page says to avoid sites holding other people's personal information, and the built-in browser guidance (`Feature map - skills, plugins, connectors, artifacts and scheduling.md`, G2) strongly advises against other people's personal data.
- **Source:** Privacy Policy (as A2); Non-User Privacy Policy, https://anthropic.com/legal/non-user-privacy-policy (effective 8 July 2026); "Ethics & responsible AI use", AI Fluency for pK–12 educators, https://academy.claude.com/courses/ai-fluency-for-k-12-educators/ethics-responsible-use (undated); "Use Claude in Chrome safely", https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely ("Updated this week"). All read 9 November 2026.
- **Kind:** Legal policies; Academy course lesson (for teachers); support article
- **Current?** Current. **28 December 2026:** The rule about needing the right to share is in the 10 December 2026 Privacy Policy. The teachers' lesson has been rewritten: its page now says to use only district-approved tools for anything with student information, and the quoted words are gone.
- **Bears on:** Anthropic has no page on a student sharing a classmate's or family member's details. Applying the pages above: describe the situation without names, don't paste others' private messages, grades or health details, and don't upload a group chat or shared document without the people in it knowing. (helper's inference)

#### C6. After sharing something by mistake: delete the chat, ask for deletion, and check the other copies
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: privacy, claude-app

- **What it says:** The nonprofit lesson's three steps: first, delete the conversation; second, for sensitive cases, request deletion through the provider's process (for Claude, see privacy.claude.com); third, follow your organization's protocols and tell the right person. It compares this to a sensitive email sent to the wrong person. The small-business takeaway: act fast. The K-12 lesson says the same and adds following the district's incident response steps. The Privacy Policy says rights requests (access, deletion, correction, objection) go to privacy@anthropic.com or through Privacy Settings, and that correcting personal data in outputs may not always be possible.
- **Source:** "Understanding privacy and data" (as C1); "Transparent AI use" (as C1); "Ethics & responsible AI use" (as C5); Privacy Policy (as A2), "Your rights". All read 9 November 2026.
- **Kind:** Academy course lessons; legal policy
- **Current?** Current. **28 December 2026:** The lessons and the Privacy Policy still give these steps. For Claude Duet, delete its own data as well (D10).
- **Find on page:** "it may not always be possible for us to do so"
- **Bears on:** Deleting the chat isn't the whole clean-up. Also: delete any memory topic made from it (B4); unshare any link (B3); remember that a thumbs rating already sent, a safety flag, or a training run already under way follows its own rules (A3, A4); and if a password or key was shared, change it, since deletion doesn't make it secret again. (helper's inference)

### D. Prompt injection and safety when Claude acts for you

The 31 October and 9 November files already cover: treating outside text as data (`Building on the Claude Platform.md`, G5; `Designing AI systems and agents.md`, G2 and G3; `Hooks, permissions and hard rules.md`, finding 1); the Cowork safety lesson's folder, scope-creep and warning-sign advice (`Delegating and preparing tasks.md`, D2; `Feature map - skills, plugins, connectors, artifacts and scheduling.md`, G4); connector labels and trust (`Feature map`, D3); the built-in browser and computer use (`Feature map`, G2 and G3). Only what's new follows.

#### D1. Prompt injection, from the user's side: anything Claude reads can carry instructions, and attacks need two things at once
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2025-11-24 | checked: 2026-12-28 | shelf: 120d | about: prompt-injection, browsers, cowork, connectors

- **What it says:** Prompt injection is malicious instructions hidden in outside content (a web page, email, document or ad) that Claude reads during a real task, so it follows the attacker instead of you. Anthropic's examples: an email with hidden white text telling an agent to forward "confidential" messages to an outside address; an email summary carrying a fake instruction to transfer $1,000; hidden page text asking for bank statements. The Cowork safety article says that for an attack to work, "two things must be true at the same time": Claude reads content from outside your trust boundary, and Claude can take actions that could harm you. Limiting either makes attacks harder.
- **Source:** "Mitigating the risk of prompt injections in browser use", https://www.anthropic.com/research/prompt-injection-defenses (24 November 2025); "Use Claude Cowork safely", https://support.claude.com/en/articles/13364135-use-claude-cowork-safely ("Updated this week"); "Use Claude in Chrome safely" (as C5). All read 9 November 2026.
- **Kind:** Research post; support articles
- **Current?** Current. **28 December 2026:** The Cowork safety page still states the two-condition rule.
- **Bears on:** The two-condition rule gives a plain test: when Claude reads untrusted things (the web, unknown emails, downloaded files), keep its power to act small (drafts only, no sending, approvals on); when it has power to act, keep what it reads trusted. (helper's inference)

#### D2. Defences are layered and improving, but Anthropic says the risk isn't zero
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2025-11-24 | checked: 2026-12-28 | shelf: 120d | about: prompt-injection, browsers, cowork, opus-4.5, opus-4.8 | see: Prompt injection, jailbreaks and poisoned data B3

- **What it says:** Anthropic trains Claude with reinforcement learning to refuse injected instructions (even authoritative or urgent ones), scans untrusted content with classifiers, checks each action before it runs in automatic-approval modes, blocks some sites, and runs red teams. Its November 2025 post reported attack success of about 1% for Opus 4.5 with improved safeguards (1.4% on its chart) against an adaptive attacker, and says "No browser agent is immune to prompt injection"; it calls the problem far from solved. The Chrome safety page (current) says Claude Opus 4.8 is much more robust, with attack success under 0.08% in internal testing, and that "The risk is not zero." The Cowork article says the chance of an attack is still above zero and that you remain responsible for what Claude does for you (messages, purchases, data changes, scheduled actions, site terms).
- **Source:** Prompt-injection research post (as D1); "Use Claude in Chrome safely" (as C5); "Use Claude Cowork safely" (as D1). All read 9 November 2026.
- **Kind:** Research post; support articles
- **Current?** Current; the figures come from different tests and models (see "Where sources disagree"). **28 December 2026:** The layers and the warning still hold, and "The risk is not zero" is still on the Chrome page. The success rates are for Opus 4.5 and 4.8; figures for Opus 5.6 are in the finding named under see.
- **Bears on:** Low rates per attempt still add up over many pages and many tasks, so the user-side habits in D3 to D6 still matter. (helper's inference)

#### D3. Claude in Chrome: a separate browser profile, nothing confidential on screen, and know what is always blocked
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: browsers, permissions, privacy, security | see: D7

- **What it says:** Claude takes screenshots of the tabs it works in, so anything visible becomes part of the conversation, and it can't filter out sensitive content. Side-panel sessions are saved to history. Advice: start with trusted sites; avoid unfamiliar sites and user-generated content from unknown sources; use a separate browser profile without access to sensitive accounts such as banking, health care or government; don't open the extension while viewing confidential information; avoid managing money or investments; avoid sites with others' personal information; review proposed actions; stop if Claude discusses unrelated topics or visits unexpected sites. A password manager integration (1Password) lets Claude sign in without seeing the password. Whatever the permission mode, Claude asks before modifying permission settings, granting authorizations, entering potentially sensitive information into websites, or permanently deleting things (emptying trash, deleting emails, files or messages). Downloading files is a protected action that still needs approval even when you've chosen "Always allow actions on this site". In any mode, Claude may not make purchases or financial transactions, create accounts, handle card or ID data, download files from untrusted sources, give investment or financial advice, make trades, change system files, or follow instructions found in emails or web content. "Skip all approvals" is only for tasks where you trust everything involved. Revoke sites under the extension's Permissions page ("Your approved sites").
- **Source:** "Use Claude in Chrome safely" (as C5); "Claude in Chrome permissions guide", https://support.claude.com/en/articles/12902446 ("Updated yesterday"). Both read 9 November 2026.
- **Kind:** Support articles
- **Current?** Current. Chrome extension in beta on paid plans. **28 December 2026:** The separate profile and most of the lists still hold. No longer right that nothing is filtered: Claude is now designed not to see passwords and card numbers you type (D7). The side panel also now starts in a mode that doesn't ask before each step.
- **Bears on:** A dedicated browser profile for Claude, with only the logins a task needs, is the single setup step that limits most of what a hijacked task could reach. (helper's inference)

#### D4. Cowork: what the safety article adds beyond the existing notes
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, permissions, security, connectors

- **What it says:** Points not already in the files listed above: be cautious about connecting folders with financial documents, credentials or personal records, since Claude can read, write and (with permission) permanently delete them; connected folders are reachable from cloud sessions while the desktop app is open, and on a computer your organization manages, connecting folders makes them reachable from cloud sessions. With the Excel and PowerPoint add-ins, Claude can pass context between them, so avoid sensitive data there while Cowork is active. Local MCP servers and desktop extensions run with the same permissions as any program on your computer; plugins bundle skills, connectors and helpers, so installing one can widen what Claude can do a lot. Scheduled tasks run while you're away: start with low-risk ones such as summaries, avoid ones that touch sensitive files, send messages, buy things or are hard to undo, review past runs on the Scheduled page, and pause or delete unused ones. For computer use, block banking, health and dating apps. Choose "Manually approve" for sensitive files, accounts, sites, unfamiliar tools and hard-to-undo actions; in "Skip all approvals" nothing checks actions.
- **Source:** "Use Claude Cowork safely" (as D1). Read 9 November 2026.
- **Kind:** Support article
- **Current?** Current. **28 December 2026:** The page still gives this advice; D8 adds two gaps it now points out.
- **Find on page:** "Claude can read, write, and permanently delete these files"
- **Bears on:** The scheduled-task advice applies to any recurring automation: make the first runs draft-only and check them before letting a task send or change anything. (helper's inference; matches the Cowork lesson's "Use scheduled tasks for drafts initially")

#### D5. Connectors: Claude sees only what you can see; retrieved data lives with the chat; revoke in two places
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, privacy, permissions | see: D9

- **What it says:** Claude 101: once connected, Claude can search, read and sometimes act in a service; it can only reach data you can reach (connecting your work email doesn't open your CEO's inbox); you can toggle individual permissions and disconnect at any time; install connectors only from trusted sources. The Google Workspace article: Claude reads data only when a request needs it, and only the minimum; Gmail access is email and attachment metadata, not attachment contents; retrieved data is stored with its chat, encrypted, and deleted when the chat is deleted. "We do not train our models on your Gmail, Drive, or Calendar connector data", but on a consumer plan with training on, content you copy from those services, or Claude replies containing it, may be used. By default Claude asks before sending, replying to or forwarding email, and before sharing, moving or trashing Drive files (on Team and Enterprise, owners decide whether members can skip that). To revoke: disconnect in Customize > Connectors, and also remove Claude at myaccount.google.com/connections. The nonprofit tutorial names two exceptions to "Claude sees what you see", both set up on purpose: a custom connector built with one shared login reaches whatever that login can, and with enterprise-managed authorization IT authorizes a connector once for everyone.
- **Source:** "Connecting your tools", Claude 101, https://academy.claude.com/courses/claude-101/connecting-your-tools, "Security and permissions" (undated); "Use Google Workspace connectors", https://support.claude.com/en/articles/10166901-use-google-workspace-connectors ("Updated over a week ago"); nonprofit data-handling tutorial (as A7), question 6. All read 9 November 2026.
- **Kind:** Academy course lesson; support article; Academy tutorial
- **Current?** Current. **28 December 2026:** You still reach only what your own account can, and still revoke in two places. But Claude can now open Gmail attachments, and in Auto mode it can send or share without asking.
- **Bears on:** An email inbox is the riskiest connector for prompt injection, because anyone can put text in it. Read-and-draft use is much safer than letting Claude send. (helper's inference, from D1's two conditions)

#### D6. Warning signs, stopping, and reporting
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: security, prompt-injection, misuse

- **What it says:** Stop a task at once if Claude starts discussing unrelated topics, tries to reach resources you didn't expect, or asks for sensitive information you didn't provide; report it through the in-app feedback button or the email in the Cowork article. Harmful or illegal content in outputs or shared chats can be reported with the "report" button on shared content or the content reporting form; safety issues go to the email in that article. Website owners can keep pages out of Claude's web search: remove the page, password-protect it, add a `noindex` tag, use robots.txt rules for images and videos, follow the linked instructions to block Anthropic's crawler, or email support with proof of domain ownership.
- **Source:** "Use Claude Cowork safely" (as D1), "Reporting suspicious behavior"; "Use Claude in Chrome safely" (as C5); "Report, block and remove content from Claude", https://support.claude.com/en/articles/7996906 (dated 4 September 2026). All read 9 November 2026.
- **Kind:** Support articles
- **Current?** Current. **28 December 2026:** The signs and the advice to stop are unchanged. The Cowork page now sends suspected prompt injection to its Model Safety Disclosure Program or safety email, and keeps the feedback button for general odd behavior.
- **Find on page:** "button on the shared content"
- **Bears on:** The in-app feedback button sends the conversation (A3). That is fine for reporting a problem, but it's another reason to think before rating chats that hold private details. (helper's inference)

#### D7. In Chrome, Claude is now designed not to see passwords, card numbers or one-time codes you type, but it can miss some, and codes it finds itself stay in the chat
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: browsers, privacy, security, permissions
- **What it says:** Everything else visible in a tab Claude is working in can still end up in its screenshots, so keep private pages closed. When a site needs a login, the desktop app, if open, can show a sign-in form meant to keep your password out of the chat (not in Claude Code); check that it names the site you expect. If no form appears, sign in on the site yourself and never type a password into the chat. Claude can also look up a one-time code in your email after asking you; it sees that code, and the code stays in the chat.
- **Source:** Use Claude in Chrome safely, https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely, "Sensitive information you enter" and "When Claude asks you to sign in". Read in full.
- **Kind:** documented. Anthropic on its own product, with no figure for how often detection misses.
- **Current?** Yes. Updates D3. For how the side panel now acts without asking at each step, see `The Claude app - surfaces, models and settings.md`, A15; for the separate cloud browser, A16 there.
- **Find on page:** "Detection won't catch everything"; "Claude sees the codes it finds, and they stay in your chat"

#### D8. Two gaps in Cowork's safety checks: a connector tool set to "Always allow" usually isn't screened, and a scheduled task you approved can sign in to sites for you while you're away
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, permissions, connectors, security, prompt-injection
- **What it says:** In "Automatically approve", Claude reviews each action for safety first. Connector tools you set to "Always allow" skip that review, unless the connector marks the tool as destructive. A scheduled task you approve can use a saved login on later runs, usually without asking. So keep tools that send, share or delete on "Always ask", and name the exact sites a scheduled task may use.
- **Source:** Use Claude Cowork safely, https://support.claude.com/en/articles/13364135-use-claude-cowork-safely, "Our safety measures" and "Be cautious with scheduled tasks". Read in full.
- **Kind:** documented. Anthropic on its own product. The advice to keep sending and deleting tools on "Always ask" is my inference; naming the sites is Anthropic's.
- **Current?** Yes. Adds to D4. A third gap, computer use, is in `Feature map - skills, plugins, connectors, artifacts and scheduling.md`, G6.
- **Find on page:** "aren't screened, unless the connector marks the tool as destructive"; "Be careful with saved logins"

#### D9. Claude can now open Gmail attachments, and in Auto mode it can send email or share Drive files without asking you
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, privacy, permissions, prompt-injection
- **What it says:** Claude can open email attachments of up to about 12 MB each, though not in every organization. Outside Auto mode it still asks before it sends, replies to or forwards email, and before it shares, moves or trashes a Drive file. In Auto, these can run without asking unless an automated check flags them or your organization requires approval, and the page says the check can miss risky actions. To approve each one, use Manual, or set the tool to "Always ask" where that option appears. In Drive, Claude can share, move or trash only files it created. Claude Duet, unlike ordinary chats, checks your connected apps every few hours by itself.
- **Source:** Use Google Workspace connectors, https://support.claude.com/en/articles/10166901-use-google-workspace-connectors, "What you can do", "How to use the connectors" and "Privacy and data handling". Read except the troubleshooting.
- **Kind:** documented. Anthropic help page.
- **Current?** Yes. Updates D5, which said Claude sees only details about attachments and asks before sending by default. Auto is becoming the default on most plans: `The Claude app - surfaces, models and settings.md`, A14.
- **Find on page:** "Open email attachments so Claude can read or work with the file"; "The check can miss risky actions"

#### D10. Disconnecting an app from Claude Duet stops new access, but what Duet already learned stays until you delete your Duet data
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-23 | checked: 2026-12-28 | shelf: 120d | about: claude-app, connectors, memory, privacy
- **What it says:** Disconnecting deletes Claude's copy of the sign-in token. To cancel the access at its source, also remove Claude in that service's own list of connected apps. Conversation history and memory stay until you delete your Duet data in the app's settings. Connections are shared, so switching an app off in Duet switches it off in Claude too, and Duet can use what Claude remembered from your ordinary chats.
- **Source:** Claude Duet safety, privacy, and security, https://claude.com/resources/articles/claude-duet-safety-privacy-and-security (23 October 2026, updated 10 December), "You have visibility into tasks and connectors". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. The same lesson as B4 and D5, for Duet. What Duet does without asking is in `The Claude app - surfaces, models and settings.md`, A13.
- **Find on page:** "stays until you delete your Claude Duet data"

#### D11. Claude Duet screens what it sends for private information, but Anthropic says it will sometimes miss, and a password request that comes by link, text or email is a fake
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-23 | checked: 2026-12-28 | shelf: 120d | about: claude-app, agents, privacy, security
- **What it says:** Before a message goes out, a check looks for two kinds of information. Login details, full card and bank numbers and government ID numbers are never to be shared, even if you ask. Health, money and other private matters need your approval, and your own request counts as approval. Duet's real sign-in form appears only inside the app, during a sign-in you asked for.
- **Source:** Claude Duet safety, privacy, and security, https://claude.com/resources/articles/claude-duet-safety-privacy-and-security (23 October 2026, updated 10 December), "Your information is handled with discretion" and "Passwords". Read in full.
- **Kind:** documented. Anthropic on its own product; it gives no miss rate and publishes no results from its testing.
- **Current?** Yes. Read what it is about to send, including the list of recipients, before you approve (my advice).
- **Find on page:** "These safeguards will occasionally miss something"; "It never arrives as a link, a text message, an email"

#### D12. A Claude Code plugin can run any code on your computer, and your permission rules and sandbox don't cover what it runs by itself
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, plugins, hooks, mcp, security, permissions
- **What it says:** Your rules apply to what Claude does with a plugin's tools, not to the plugin's own hooks, background monitors and servers, which run outside the sandbox with your full access. A plugin can also carry a "mod", code that runs inside Claude Code itself. With automatic updates on, files you checked can change later. Before installing, read hooks/hooks.json, .mcp.json and everything in bin/, because the install screen shows that a hook exists but not what it does. Uninstalling can leave sign-in tokens behind and doesn't cancel them, so also remove Claude Code in that service's connected apps.
- **Source:** Plugin security and trust, https://code.claude.com/docs/en/plugins/security. Read in full.
- **Kind:** documented. Anthropic's Claude Code docs.
- **Current?** Yes. Makes D4's short warning exact. What Anthropic's own scan of listed plugins does and doesn't promise is in `Feature map - skills, plugins, connectors, artifacts and scheduling.md`, C8.
- **Find on page:** "can execute arbitrary code on your machine with your user privileges"

#### D13. Claude in Chrome may click "send" or "submit" without asking: it depends on how you word the request and on the permission mode
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: browsers, permissions
- **What it says:** This covers sending email, posting, submitting forms and messaging people for you. To look first, say so in the request. Anthropic's sample prompt for logging sales calls ends by telling Claude not to submit and to show everything before saving. It also suggests switching to "Manually approve" ("Ask before acting" in the older side panel).
- **Source:** Log sales calls to your CRM, https://academy.claude.com/use-cases/log-sales-calls-to-your-crm, "Permissions before taking actions". That section and the sample prompt read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Sending and submitting are not on D3's list of things Claude always asks about. The side panel now starts in a mode that doesn't ask at each step (`The Claude app - surfaces, models and settings.md`, A15).
- **Find on page:** "depends on your request and your permission mode"

### E. Age and accounts (pointer only)

#### E1. Consumer Claude is 18+; see "Learning and schoolwork.md", A1 and A2
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-10 | checked: 2026-12-28 | shelf: 120d | about: children, privacy, regulation

- **What it says:** The age rule, age assurance and the K-12 offerings are in "Learning and schoolwork.md", findings A1 and A2. One privacy-side addition: the current Privacy Policy says the services aren't directed to anyone under 18, that Anthropic doesn't knowingly collect data from children under 18 and has measures to detect and remove them, and that if you verify your age or identity it may collect ID details, photos or video (including facial geometry templates, which may count as biometric data in some places) and the result. Anyone who thinks a child has provided data can email privacy@anthropic.com.
- **Source:** Privacy Policy (as A2), sections on verification data and children. Read 9 November 2026.
- **Kind:** Legal policy
- **Current?** Current. **28 December 2026:** The 10 December 2026 Privacy Policy says the same about under-18s and about age or identity checks.
- **Find on page:** "any information from children under the age of 18"
- **Bears on:** Nothing beyond the pointer.

### F. Rules for businesses, developers and special programs (added 28 December 2026)

#### F1. Opus 5.6 and every Fable and Mythos 5 model come with at least 30 days of stored data by default, which changes nothing for personal plans but matters to companies with a no-storage deal
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: privacy, api, claude-code, opus-5.6, fable-5.2, mythos-5.2, monitoring
- **What it says:** Anthropic calls its strongest models "Covered Models" and keeps their prompts and answers for at least 30 days (longer if flagged or legally required), because some misuse shows only across many requests. It says Free, Pro, Max and Ultra are unaffected, since it already kept that data. Companies with a "zero data retention" deal must turn storage on for a workspace, which then covers every model used there, or qualify for an exception. Eligible companies can keep using Opus 5.6 without storage for internal work and for products whose users can't prompt Claude. Another route, Enterprise Frontier Safeguards (in public beta), keeps the data in the company's own cloud storage. Models not on the list, such as Opus 5.5, still work without storage.
- **Source:** Data retention practices for Covered Models, https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models; Covered Models, https://support.claude.com/en/articles/15425695; API and data retention, https://platform.claude.com/docs/en/manage-claude/api-and-data-retention, "Model-specific data retention requirements". The first two read in full.
- **Kind:** documented. Anthropic's help pages and docs.
- **Current?** Yes. Opus 5.6 joined the list on 21 December 2026; Sonnet 5.6 is not on it.
- **Find on page:** "are unaffected by this update, since we already retain inputs and outputs"; "Claude Opus 5.6"

#### F2. "Zero data retention" covers less than it sounds: not the Claude apps, not every developer feature, and not flagged content
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, api, managed-agents, claude-code
- **What it says:** The deal is for companies using the API. It leaves out every personal plan, chat on Team and Enterprise, the developer Console and tools made by others; Claude Code on Enterprise has its own separate offer. The newest top models need storage by default (F1). Features that must store things follow their own rules, and using them isn't blocked: uploaded files stay until deleted or expired, batch jobs 29 days, code execution data up to 30 days, and Managed Agents sessions until you delete them. A session flagged by safety systems can still be kept up to 2 years.
- **Source:** API and data retention, https://platform.claude.com/docs/en/manage-claude/api-and-data-retention, "What Legacy ZDR does not cover", "Feature eligibility" and "Retention regardless of arrangement". Those sections read.
- **Kind:** documented. Anthropic's docs.
- **Current?** Yes. The business side of A4. The Claude Code offer is in F7.
- **Find on page:** "Anthropic may retain inputs and outputs for up to 2 years"; "Claude Teams and Claude Enterprise product interfaces"

#### F3. For companies using the API, Anthropic staff may look at what safety systems flag unless the company turns that off, and approved companies can get a log of each look, but not for the Claude apps
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, api, monitoring, managed-agents
- **What it says:** Human review is on by default in new workspaces that store data with Anthropic. Eligible companies can turn it off, but Managed Agents and batch jobs then stop working in that workspace. "Access Transparency", which a company must be approved for, records each time an Anthropic employee views covered content, with the team and reason but not the person's name, within 2 business days. It leaves out Claude Enterprise seats, Cowork, Chrome, all personal plans and automated checks, so an empty log does not mean nothing processed the data.
- **Source:** Human Review and Access Transparency, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/human-review-and-access-transparency; Access Transparency, https://platform.claude.com/docs/en/manage-claude/access-transparency, "What Access Transparency does not cover". The first read in full, the second in part.
- **Kind:** documented. Anthropic describing its own record; a way to check it independently is in beta.
- **Current?** Yes. For personal accounts see A5.
- **Find on page:** "default for new workspaces that use Anthropic-managed storage"; "that processing does not generate"

#### F4. If you use Claude to give someone else medical, legal, money, hiring or school decisions, a qualified person must check them first and the person must be told AI was used
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-08 | checked: 2026-12-28 | shelf: 120d | about: misuse, regulation, law, medicine, finance, education, elections, model-welfare, robots
- **What it says:** The rule covers advice or decisions about a particular person, such as a diagnosis, a tax return, a job screening or a school admission. General information, and help understanding what a professional already told you, are exempt, and some decisions wholly in the person's favor, such as paying an insurance claim, can skip the human check. Chatbots that talk to the public must say they are AI. Machines that act on Claude's output without human approval and could hurt someone need an operator who can stop them. Tracking people without consent is banned, live or from old data. The version in force since 12 November 2026 also dropped the blanket ban on personalized campaign messages and added one on sustained, needless cruelty to Claude, which doesn't cover ordinary frustration or testing.
- **Source:** 2026 Usage Policy update, https://www.anthropic.com/news/2026-usage-policy-update (8 October 2026), read in full; Usage Policy, https://www.anthropic.com/legal/aup (now marked effective 8 December 2026), "High-risk Use Case Requirements" and "Additional Use Case Guidelines" read in full, the rest searched.
- **Kind:** documented. Anthropic's own rules and its summary of the changes.
- **Current?** Yes. Replaces the August 2025 update. Anthropic says the human check and the duty to tell people are not new, only spelled out more clearly. The policy page carries a later date than the announced one; what changed on 8 December was not found.
- **Find on page:** "The updated policy takes effect on November 12"; "must be clearly told that AI was used to produce it"

#### F5. Verified life-science organizations can get looser biology limits, in return for 30 days of stored data and possible review
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: bio, privacy, science, opus-5.6, sonnet-5.6
- **What it says:** Claude's biology safeguards sometimes stop ordinary research. A beta program relaxes them for organizations on Team, Enterprise or the API that pass a check. It includes Opus 5.6 and Sonnet 5.6. Individuals can't join, nor can Pro, Max or Ultra accounts, and Fable models keep their full limits. Use is stored for 30 days with automated monitoring and, rarely, human review. Patient health data is not allowed.
- **Source:** What is the Life Sciences Verification Program?, https://support.claude.com/en/articles/16975617-what-is-the-life-sciences-verification-program. Read in full.
- **Kind:** documented. Anthropic help page about its own program.
- **Current?** Yes; it is in beta and its terms may change. The stricter second grant is in F6.
- **Find on page:** "We grant access to a verified organization, not to a person"; "30-day data retention for program usage"

#### F6. The life-science program has a second, stricter grant that lifts every life-science block, for one project at a time
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-17 | checked: 2026-12-28 | shelf: 120d | about: bio, science, monitoring, privacy, opus-5.6, sonnet-5.6, sonnet-5.5, mythos-5.2
- **What it says:** The ordinary "Standard Use" grant covers a team's daily work with looser filters and is renewed yearly. The "High-risk Use" add-on covers a single research project, needs extra vetting, is renewed every six months and removes all safeguards that block life-science requests. Other limits, such as those on hacking, stay. In exchange, Anthropic moves from blocking each request to checking use afterwards against what the organization said it would do, and can report departures to its admins. The stored data can't be used for training.
- **Source:** Introducing the Life Sciences Verification Program, https://www.anthropic.com/news/life-sciences-verification-program, read in full; What is the Life Sciences Verification Program?, https://support.claude.com/en/articles/16975617-what-is-the-life-sciences-verification-program, "What's included with LSVP?".
- **Kind:** documented. Anthropic announcing its own program.
- **Current?** The two grants still exist, in beta. The models have moved on: in September the High-risk grant was open for Opus 5 and Sonnet 5, and for Mythos only to a few extra-vetted bodies. The help page now lists Opus 5.6 and Sonnet 5.6 in the program, without saying which grant each needs, and says Sonnet 5.5 is loosened only through the add-on. Who can join is in F5.
- **Find on page:** "It removes all safeguards that block life sciences requests"; "only through the High-risk Use add-on"

#### F7. For Claude Code on Enterprise, "zero data retention" needs Anthropic's approval, and it switches off cloud sessions, Remote Control, artifacts and Claude Tag
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, claude-code, artifacts, business
- **What it says:** It isn't in the standard Enterprise plan, and Anthropic turns it on one organization at a time. It covers the prompts and answers of Claude Code itself, not claude.ai chat, Cowork, Claude in Chrome or data handled by outside tools and MCP servers. Features that must store things stop working in Claude Code, including Claude Docs and Sheets and sending feedback. If a session is flagged for breaking the rules, its contents may still be kept up to 2 years.
- **Source:** Zero data retention, https://code.claude.com/docs/en/zero-data-retention. Read in full.
- **Kind:** documented. Anthropic on its own terms.
- **Current?** Yes. This is the separate Claude Code offer F2 mentions. For health data there is another route (F12).
- **Find on page:** "cannot be enabled from your admin settings"; "Cowork sessions are not covered by ZDR"

#### F8. Zero data retention follows the account a developer signs in with, so a personal login or another organization's key isn't covered
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: privacy, claude-code, permissions, opus-5.6, opus-5.5
- **What it says:** Only sessions signed in to the organization that has the deal are covered. Administrators can require that for claude.ai logins with the managed settings `forceLoginMethod` and `forceLoginOrgUUID`. Opus 5.6, the default on most plans, needs stored data unless Anthropic confirms the organization may use it without storage for its own internal work and the organization accepts any required terms. If Claude Code says data retention must be enabled, `/model claude-opus-5-5` switches to Opus 5.5.
- **Source:** Zero data retention, https://code.claude.com/docs/en/zero-data-retention, "Route Claude Code traffic to your ZDR organization" and "Model availability under ZDR". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Adds to F1. The model part changes with each release.
- **Find on page:** "those sessions are not covered"; "Claude Opus 5.6, the default model on most plans"

#### F9. Under Enterprise Frontier Safeguards the company must watch for safety flags itself and answer each within 7 days, or it may lose access
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, api, monitoring, business
- **What it says:** This is the arrangement that lets a company use the strongest models without Anthropic keeping its prompts (F1). No Anthropic reviewer reads the content. Automated checks can instead open a "Safety Case", which the company's own team investigates. Anthropic expects these to be rare. It sends no alert when one opens, so the company must watch its storage or keep asking the API. It has 7 calendar days to say whether there was a violation, and companies that confirmed the program's requirements on joining must also respond to alerts within 48 hours. Anthropic doesn't say when a response file is invalid, and an invalid one counts as no answer. If a case stays unanswered, Anthropic may suspend access.
- **Source:** Review Safety Cases, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/flagged-cases, read in full; Safety Case files, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/safety-case-files, searched for file rules and expiry; Enterprise Frontier Safeguards FAQ, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/faq, read in full.
- **Kind:** documented. Anthropic on its own program.
- **Current?** Yes, in beta. The flagged transcripts expire after up to 30 days, so copy what you need. Which features stop working is in `Building on the Claude Platform.md`, I9. Not for patient data (F12).
- **Find on page:** "Anthropic doesn’t notify you automatically"; "Respond within 7 calendar days"; "Anthropic doesn’t tell you when a file is invalid"

#### F10. A company's own encryption key can't be removed or replaced once attached, and Anthropic can still keep some records outside it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, security, api, business
- **What it says:** The company can switch the key off, which cuts off Anthropic's access within about an hour, but if the key is deleted the data is lost for good. On the developer platform, a workspace with a key must store data, so it can't use the older zero-retention deal, though it can use Enterprise Frontier Safeguards. On Claude Enterprise, a key and Claude Code's zero retention can go together. In three narrow cases Anthropic may save specific records under its own key: where the law requires it, for an urgent risk of serious harm, or for certain breaches of its commercial terms. Except in screening for child abuse material, a person must decide this. Every instance is logged for the customer.
- **Source:** Customer-managed encryption keys, https://platform.claude.com/docs/en/manage-claude/cmek; CMEK, data retention, and ZDR, https://platform.claude.com/docs/en/manage-claude/cmek-data-retention. Both read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Results of automated safety scans, though not the conversations, stay readable after the key is withdrawn. What the key covers and switches off on Enterprise is in `Hooks, permissions and hard rules.md`, 70 and 71.
- **Find on page:** "you can’t remove or replace it"; "preserve specific records under Anthropic-managed encryption"

#### F11. Anthropic's tamper-evident log can prove that a recorded staff access wasn't changed later, not that every access was recorded
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, api, monitoring, security, anthropic-company
- **What it says:** For companies with Access Transparency (F3), each recorded access goes into a signed log that can only be added to. The customer can check it against signed snapshots, called checkpoints, that it saved earlier. Anthropic states the limit itself: the log doesn't prove that every access was recorded, or that an entry describes it accurately. Catching a rewritten history depends on the customer keeping its own checkpoints, and Anthropic says to check at least daily.
- **Source:** Verify Access Transparency events with the transparency log, https://platform.claude.com/docs/en/manage-claude/access-transparency-log, from the start through "Retention and deletion", and "Keep your own checkpoint archive". Those sections read.
- **Kind:** documented. Anthropic on its own product, though a customer can run the check itself.
- **Current?** Yes; the log is in beta. Entries are never deleted, even after the organization is.
- **Find on page:** "does not prove that every access was recorded"

#### F12. Anthropic's health-privacy contract covers its strongest models only in certain setups, and not cloud Cowork or Claude on Amazon Bedrock or Google Cloud's Agent Platform
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: privacy, law, medicine, api, claude-code, cowork, opus-5.6, amazon, google
- **What it says:** HIPAA is the US health-privacy law, and a Business Associate Agreement (BAA) is the contract needed before giving a supplier patient data. With one signed, the strongest models ("Covered Models", F1) can be used through the HIPAA-ready API, chat on a HIPAA-ready Enterprise plan, and Claude Code and Cowork running on the user's own computer once the HIPAA configuration is applied to both. Claude Code and the API with zero retention are covered too, but can't use those models unless Anthropic has confirmed Opus 5.6 for that organization. Not covered: Claude Code or Cowork through another company's cloud, and Enterprise Frontier Safeguards. Being able to pick a model doesn't mean the contract covers that use.
- **Source:** Covered Models under a Business Associate Agreement (BAA), https://support.claude.com/en/articles/15455031-covered-models-under-a-business-associate-agreement-baa. Read in full.
- **Kind:** documented. Anthropic on its own contract; cloud providers may offer their own.
- **Current?** Yes, but coverage moves with each release, so check the page's table before sending patient data. Claude through Microsoft Foundry can be covered (F13); Claude Tag (F15) and Managed Agents (F14) are not.
- **Find on page:** "is not a HIPAA-eligible service"; "The BAA doesn't cover Cowork in the cloud"

#### F13. A zero-retention setting in Anthropic's own Console doesn't carry over to Claude used through Microsoft Foundry
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, api, microsoft, claude-code, medicine
- **What it says:** On Foundry, Microsoft's service for running AI models, what Anthropic keeps is set for each Azure subscription. The older zero-retention deal is off unless Anthropic has turned it on for that subscription. Anthropic also receives the identifiers of the Azure account on every call. Health-privacy cover needs a contract with Anthropic and the HIPAA configuration on the subscription, plus a contract with Microsoft where Azure hosts the model. It doesn't cover Claude Code through Foundry.
- **Source:** Data handling on Claude in Microsoft Foundry, https://platform.claude.com/docs/en/manage-claude/microsoft-foundry-data-handling. Read in full.
- **Kind:** documented. Anthropic on its own service.
- **Current?** Yes. Where Foundry runs each model is in `Meta, Microsoft, Amazon and Apple.md`, E6.
- **Find on page:** "don’t apply to these calls"; "doesn’t cover Claude Code through Microsoft Foundry"

#### F14. Deleting a Managed Agents session leaves the files you uploaded, memory stores and saved logins behind
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, privacy, memory
- **What it says:** Managed Agents is Anthropic's hosted service for running agents. It keeps a session's history until you delete the session; archiving doesn't remove it. Deleting also removes files the session made, so download those first. Files you uploaded, memory stores and vaults (where logins are kept) must each be deleted separately. The state of the sandbox, the computer the agent worked on, is kept for 30 days after it was created. A running session can't be deleted.
- **Source:** Review and monitor agent sessions, https://platform.claude.com/docs/en/managed-agents/secure-deployment-monitoring. Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes; the product is in beta. The page also says it isn't eligible for zero data retention or the health-privacy contract.
- **Find on page:** "Not deleted with the session. Delete them separately"; "Kept for 30 days after the sandbox is created"

#### F15. Deleting a Slack message or a memory doesn't remove it from Claude Tag's own record of the conversation
- **Track:** status: current | by: Anthropic; Claude Academy | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, privacy, memory, business, connectors
- **What it says:** Claude Tag, Claude inside Slack, keeps a transcript of each session with Anthropic: messages it was shown (guests' too), files, search results and what it did. Transcripts are kept until something deletes them. Removing a channel's scope, its settings page in Claude, deletes that channel's transcripts, memory and published pages; disconnecting the workspace deletes them for every channel, along with direct messages to Claude held there. Neither reaches tickets or pull requests Claude made elsewhere, and notes saved to shared workspace memory outlast the channel. On Enterprise, an owner can also have inactive sessions deleted after 30 days or more. Because it stores all this, Claude Tag isn't offered with zero data retention, a company's own encryption key or the HIPAA setup.
- **Source:** Data lifecycle and deletion, https://claude.com/docs/claude-tag/concepts/data-lifecycle, read through the tables of actions; Claude Tag admin guide, https://academy.claude.com/tutorials/claude-tag-admin-guide, "For companies that handle PHI" and "Retention and deletion"; Security and data handling, https://claude.com/docs/claude-tag/concepts/security-and-data, read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. The admin guide says no control deletes a single thread's transcript, but the docs describe one route (see "Where sources disagree"). Pages Claude publishes can be opened by anyone with access to the channel, which for a public channel is the whole workspace.
- **Find on page:** "Deleting or editing a message or file in Slack doesn’t remove it from a transcript"; "there is no control that deletes a single thread's transcript"; "Claude Tag isn’t available to organizations with Zero Data Retention"

#### F16. If Claude Tag is allowed to answer in a Slack channel shared with another company, that company's people can read its replies and usually use its connections there
- **Track:** status: current | by: Anthropic; Claude Academy | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, privacy, permissions, connectors, business
- **What it says:** By default Claude Tag stays silent in channels shared with another company and wherever a guest is present. An admin can open them. In a shared channel it then has no memory, skills, code repositories or workspace search, but it can still use connections attached directly to that channel or set up for shared channels. The other company's people can ask it to use those, unless an Enterprise plan limits who may tag it. Before sharing a channel or turning Claude on there, check what is attached and remove anything you don't want them to reach.
- **Source:** Claude Tag admin guide, https://academy.claude.com/tutorials/claude-tag-admin-guide, "Guests and Slack Connect"; Security and data handling, https://claude.com/docs/claude-tag/concepts/security-and-data, "Isolate credentials between channels". Those sections read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Inside one company the same idea holds: access follows the channel, not the person (`Agent protocols, identity and payments.md`, F5).
- **Find on page:** "as available to the other company"; "including bundles attached before the channel was shared"

#### F17. Running Anthropic's Agent Proxy in your own network still sends Anthropic details of each request, by default including cookies and some API keys
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, security, claude-code, claude-app, business
- **What it says:** The self-hosted Agent Proxy carries the outgoing web traffic of Claude's cloud sessions that a company runs on its own machines. Before forwarding a request it generally sends Anthropic a description: the address, the whole query string and the headers, including cookies and any API key not in the Authorization header. Bodies are left out today, but GitHub traffic is passed on whole when Anthropic manages the git access. What Claude reads and writes reaches Anthropic in the transcript, with or without the proxy. To hold values back, redact or strip them, or block requests with a hook; redaction doesn't cover the request's path or that GitHub traffic.
- **Source:** What the self-hosted Agent Proxy sends to Anthropic, https://code.claude.com/docs/en/self-hosted-agent-proxy-data. Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. The proxy is in public beta and needs Claude Tag, and the page marks the point about bodies as true "today".
- **Find on page:** "including cookies and API keys in headers other than Authorization"

## Where sources disagree

- **Opt-out or opt-in?** The Privacy Policy and Consumer Terms describe training as happening unless you opt out in account settings. The Privacy Center articles on training describe it the other way round: you choose to allow use of your chats, or otherwise explicitly opt in. The news post says users choose at sign-up without saying which way the switch starts. Either way, the setting in Settings > Privacy decides; check what yours says rather than assuming.
- **What the 30-day figure covers.** The 2025 news post (and, in its own words, the Claude Code data page) says people who don't allow training keep a 30-day retention period. The current consumer retention article gives 30 days only for removing deleted chats from the back end; otherwise it says data is kept as long as reasonably necessary and that you can delete chats at any time. No consumer page says how long chats you never delete are kept; only the nonprofit tutorial, for Team and Enterprise, says they stay until the person deletes them. The likely reading (helper's inference) is that 30 days is the back-end limit after deletion, not an automatic wipe of chats you keep.
- **Chrome and sensitive information.** The Chrome safety page lists inputting sensitive data among the things Claude is prohibited from, apart from what you type in its secure sign-in form and codes you approve. The permissions guide says entering "potentially sensitive information into websites" always needs your confirmation, implying it can happen with approval. Its separate blocked list names card and ID data.
- **Deleting one Claude Tag thread.** Anthropic's admin guide says no control deletes a single thread's transcript. Its docs say a session can be deleted through the Compliance API, the tool companies use to pull records. Both can be true if the guide means buttons on the settings pages, but if you need one thread gone, ask about the API route. (F15)
- **Prompt-injection numbers.** The November 2025 research post gives about 1% (1.4% on the chart) for Opus 4.5 against an adaptive attacker; the current Chrome page gives under 0.08% for Opus 4.8 in internal testing. Different models, safeguards and tests; not comparable as a trend. Newer figures, for Opus 5.6, are in `Prompt injection, jailbreaks and poisoned data.md`, B3.

## What first-party sources don't cover

- **Students sharing classmates' or family members' details.** Only general rules (Privacy Policy, Non-User Privacy Policy) and the teacher-facing K-12 lesson. Searched Academy: "student privacy classmates personal information AI responsible use"; "sensitive information privacy settings what to share with Claude".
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
