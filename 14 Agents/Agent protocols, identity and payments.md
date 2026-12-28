# Agent protocols, identity and payments

The shared rules that let AI agents (models that act in steps with tools) reach other software, work with other agents, prove who they are, and buy things: MCP, A2A, Agent Skills as a standard, agent sign-in, and the payment protocols ACP, AP2, UCP and x402. It also covers building an MCP server that works in Claude, and MCP Apps (interactive pages inside a chat). The Model Hardware Standard is here in outline. Setting up connectors in Claude is in `Feature map - skills, plugins, connectors, artifacts and scheduling.md`; designing good tools, and choosing sign-in for a server, are in `Building on the Claude Platform.md`; attacks through tools and skills are in `Prompt injection, jailbreaks and poisoned data.md`.

## In short

As of 2026-12-28.

- **One of these standards has clearly won wide use: MCP, the way agents connect to tools.** Its software kits were downloaded over 700 million times in 30 days in November 2026. That counts installs, many of them automatic, not people. Rival companies support it, and a foundation holds it alongside A2A and Agent Skills (A1, A2, A3).
- **MCP changed in July 2026, so older guides are wrong.** Sessions and the opening handshake are gone; Sampling, Roots, Logging and the old SSE transport are being retired. The next version is planned for 30 March 2027 (B2).
- **You do not always need MCP.** An agent with a terminal and open internet can often use command lines and direct calls. MCP earns its place when you must limit what an agent reaches, keep keys away from it, let people sign in, or keep a log. If tool lists and results fill the model's context, let it call the tools from code it writes, in a sandbox; the saving depends on the job (C1, C2, C3, C13).
- **Treat every MCP server as code from a stranger.** The protocol does not check a server's claims about itself. In a May 2026 scan, 41% of reachable servers asked for no sign-in (most of those sampled were demos), and all 119 sign-in systems that could be tested had a flaw. If you build an app that connects to MCP servers with the official Python kit, update it, and pass the `issuer` setting where the advisory asks for it. The official Registry checks who published a server, not whether it is safe, and in one count about one in five public servers with no sign-in changed their tools within three weeks, so look again after you approve one. Approve only a sign-in you started yourself, because the app name on the screen can be faked. Headline "share of risky servers" figures from scanners are unreliable (C4 to C8, C10, C12, C14).
- **Building an MCP server for Claude? Get the basics right, and don't count on the newest features.** Keep results short, mark failures as failures and say what to do next, separate reading from changing, and test every tool yourself first. Build for the July 2026 version but keep answering the older one; with the TypeScript and Go kits you must turn the new one on. Long-running tasks, questions to the user, file transfer and MCP Apps (interactive pages in the chat) each work only in some Claude products, plans or organizations (L1, L2, L3, L8 to L12, L15, M2, M5).
- **A2A, for agents handing work to other agents, is real but less proven.** Big clouds support it and its backers name production users, such as Huawei's phone assistant, but the public counts are of backers, not use. A team running it had to add who was asking, and where answers came from, themselves (D1, D2, D3).
- **Agents are getting their own identities in place of shared keys, but it is early.** One proposal, WAG, written by people from Anthropic, OpenAI, Okta and others, became a working-group draft at the IETF (the internet's standards body) on 22 December; Claude supports it in beta. An identity says which agent is calling. It does not say who told it to, or whether this call is wise, so check each important action separately. Anthropic's rule of thumb: an agent working for no one person signs in as itself, and one working for a person uses that person's access (F1 to F4, F8).
- **Agents buy very little so far.** They made under 0.5% of transactions on one large payment network over Black Friday weekend, and about 500 Uber Eats orders in a week. Most x402 payments do not appear to come from agents. OpenAI dropped its first in-chat checkout and came back in November with a wallet that asks you to approve each purchase (G2, G3, H1, H2, H3).
- **A signed payment proves what you authorized, not that the agent chose well.** In tests, one false sentence in a listing moved two of five models towards the dearer of two equal products. In Anthropic's test, people whose agent ran on a weaker model got worse prices and mostly did not notice (I1, I4).
- **If your agent makes a mistake with your bank login, expect the bank to say it is your loss.** Wells Fargo, Chase and Citi wrote that into their terms in autumn 2026, as far as the law allows. Whether it holds when an agent is hijacked is untested. Never give an agent a bank password, and choose tools that ask you before each purchase (G3, J1, J2).

## Where sources disagree

- **Is MCP worth its cost?** Simon Willison says yes for anything more locked down than a terminal agent. Armin Ronacher's agent supports it only through code the model writes; he says that is good enough for many uses today, though most servers are not built for it yet. One controlled test, on a single coding job, found the agent software around the model mattered more than MCP against command line; MCP cost from 0.43 to 29 times as much (C1, C2, C3). They agree more than the "MCP is dead" talk suggests: full terminal agents rarely need it. Tests on many real tasks would settle the rest.
- **How bad is MCP security?** Scanners call 97% of servers risky; hand checks found under half of sampled alerts were true (C7). Hand-checked sign-in flaws were still found in every one of 119 servers, though those were chosen for being testable (C6). Both can be right: the flaws are common, and the scanner percentages mean little.
- **One tool with an `action` setting, or separate tools?** Anthropic's API guide advises grouping related operations, such as creating, reviewing and merging, into one tool (`Building on the Claude Platform.md` D3). Its connector directory rejects a tool that mixes reading and changing data, and would rather have creating, updating and deleting apart too (L1). For a connector, follow the directory. Inside your own app grouping can still make sense, but if a group mixes the two, a person can no longer allow lookups while confirming changes.
- **Is it safe to show a stranger's MCP App?** The project's overview says chat apps can show one "without trusting the server author completely". Its specification lists misleading content as a risk that remains (M3). The frame protects your data and the chat page, not your judgment.
- **Is WAG a standard?** Anthropic calls it an open standard. Its own draft text calls it early and exploratory, and an IETF group has only just adopted it (F2). Plan for changes.
- **How big is agent shopping?** Salesforce says AI "influenced" nearly $1 in $4 spent online in Cyber Week. Adyen says agents made under 0.5% of transactions. The first counts any AI touch in online sales worldwide; the second counts purchases, as a share of everything Adyen processes (H1). On x402, $52.7 million raw, $25.6 million screened and $15 million adjusted differ by date, blockchains and filter (H3).
- **Is the customer's permission enough for an agent to use a website?** An appeals court, in an early ruling, said the user, not the agent's maker, was probably the one accessing the site when the agent ran in the user's own browser. A trial judge said permission may not be enough when the maker's servers log in. Contract claims are open (J3).
- **Who pays when a hijacked agent moves money?** Banks' terms say the customer. One lawyer argues federal law puts it on the bank, and California is looking into the terms. No court or regulator has ruled (J1).

## Findings

### A. The map: which standard does what, and who runs it

#### A1. The standards do different jobs: MCP links an agent to tools, A2A to other agents, and buying takes several more
- **Track:** status: current | by: Agentic AI Foundation | from: outside | published: 2026-10-06 | checked: 2026-12-28 | shelf: 365d | about: protocols, mcp, agents, finance
- **What it says:** A protocol is an agreed format so that software from different makers can work together. MCP connects an agent to tools and data. A2A lets independent agents find each other and hand over tasks. In shopping, UCP covers products, carts and checkout, AP2 records what the person authorized, and x402 lets software pay for web resources. The foundation's editor says none of these is the whole checkout, and a real purchase combines several.
- **Source:** There Is No One Agentic Commerce Protocol, https://aaif.io/blog/there-is-no-one-agentic-commerce-protocol; A2A joins AAIF's open agentic stack, https://aaif.io/blog/a2a-joins-aaif (17 August 2026). Both read in full.
- **Kind:** opinion. The foundation that hosts MCP and A2A, describing a tidy division it has an interest in.
- **Current?** Matches how the projects describe themselves.
- **Find on page:** "None is the entire checkout line"; "each cover distinct layers of the open agentic stack"

#### A2. MCP, A2A and Agent Skills now sit in one Linux Foundation body, so no single AI company owns them
- **Track:** status: current | by: Anthropic; Agentic AI Foundation | from: anthropic | published: 2025-12-09 | checked: 2026-12-28 | shelf: 365d | about: protocols, mcp, skills, governance
- **What it says:** Anthropic, Block and OpenAI founded the Agentic AI Foundation in December 2025, with support from Google, Microsoft, AWS and others. Anthropic gave it MCP, Block gave goose (an agent) and OpenAI gave AGENTS.md. A2A, started by Google, joined in August 2026, and Agent Skills in October. MCP's maintainers kept control of decisions. x402 has its own separate foundation (G5), and AP2 went to the FIDO Alliance (G1).
- **Source:** Donating the Model Context Protocol, https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation; Donating Agent Skills, https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation; A2A joins AAIF, https://aaif.io/blog/a2a-joins-aaif. All read in full.
- **Kind:** reported. The donors and the host on their own decisions.
- **Current?** Yes. More on the skills donation in `Skills.md` 27.
- **Find on page:** "co-founded by Anthropic, Block and OpenAI"; "Engineers from Anthropic, Google, OpenAI, and other companies will maintain"

#### A3. MCP's software kits were downloaded over 700 million times in 30 days in November 2026, up from more than 90 million a year earlier
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: 2026-11-24 | checked: 2026-12-28 | shelf: 120d | about: mcp, adoption
- **What it says:** Total downloads passed 5 billion, more than 4.5 billion of them in the past year. ChatGPT, Claude and Visual Studio Code are among the apps that support it. The chart covers five kits (Python, TypeScript, C#, Rust and Ruby), so totals elsewhere may count a different set. Downloads include automated installs.
- **Source:** Two Years of MCP Builders, https://blog.modelcontextprotocol.io/posts/mcp-turns-two/, read in full; the monthly figures are in the chart's description.
- **Kind:** measured. The project counting its own downloads from public registries, in a celebratory post.
- **Current?** Newest figure found.
- **Find on page:** "our SDKs just crossed 5 billion total downloads"

### B. MCP: how it works and what changed

#### B1. In MCP the app you use stays in charge: it holds the conversation, and each server should see only its part
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: 2026-07-28 | checked: 2026-12-28 | shelf: 365d | about: mcp, protocols, privacy
- **What it says:** Before MCP, each pairing of an AI app and a service needed its own code. With it, a service is wrapped once as a "server" and any app with an MCP "client" can use it. Servers offer tools (actions), resources (data) and prompts (templates). The app, called the host, runs one client per server, asks for the user's consent and controls what passes between servers. A server should not read the whole conversation or see other servers. Anthropic released it in November 2024, borrowing the idea from the Language Server Protocol used by code editors.
- **Source:** Architecture, https://modelcontextprotocol.io/specification/2026-07-28/architecture, read in full; Introducing the Model Context Protocol, https://www.anthropic.com/news/model-context-protocol.
- **Kind:** documented. The project's own design rules. The app must enforce them; the protocol cannot.
- **Current?** Current specification.
- **Find on page:** "Servers should not be able to read the whole conversation"; "replacing fragmented integrations with a single protocol"

#### B2. Since 28 July 2026 MCP has no sessions, and anything written earlier about handshakes, Sampling or SSE is out of date
- **Track:** status: current | by: Model Context Protocol maintainers (David Soria Parra, Den Delimarsky) | from: expert | published: 2026-07-28 | checked: 2026-12-28 | shelf: 120d | about: mcp, protocols, api
- **What it says:** Each request now stands alone, so any copy of a server can answer it. A server that must remember something hands the model an ID to pass back. If a tool needs an answer from the user, it replies "input required" and the app retries with the answer. Roots, Sampling and Logging still work for at least twelve months but should not be used in new work; the older HTTP+SSE transport has a year to go. This breaks code that relied on session IDs. From 2027 new versions are due each March and September, the next on 30 March 2027.
- **Source:** The 2026-07-28 Specification, https://blog.modelcontextprotocol.io/posts/2026-07-28/; A More Predictable Release Cycle, https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/ (11 November 2026). First read in full, second in part.
- **Kind:** documented. The maintainers on their own release.
- **Current?** Latest version on the check date. How to build for it: `Building on the Claude Platform.md` D30.
- **Find on page:** "Roots, Sampling, and Logging are deprecated"; "targeting March 30, 2027"

#### B3. Sign-in is optional in MCP; when a server uses it, it must not pass your token on to another service
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: 2026-07-28 | checked: 2026-12-28 | shelf: 365d | about: mcp, protocols, security, permissions
- **What it says:** Remote servers that require sign-in use OAuth 2.1, the system behind "sign in and allow access" screens. Local servers take their keys from the computer they run on. Accepting a token meant for something else and forwarding it is forbidden, because the next service can no longer tell who is really calling. Apps that have not met a server before now identify themselves with a small public file (a Client ID Metadata Document). The older way, Dynamic Client Registration, is being retired and was the most common weak spot in C6.
- **Source:** Authorization, https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization; Security Best Practices, https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices. Read in part.
- **Kind:** documented. What the rules say; C5 and C6 show what servers did.
- **Current?** Current specification.
- **Find on page:** "Authorization is OPTIONAL for MCP implementations"; "Token passthrough is explicitly forbidden"

#### B4. Companies can now approve a connector once for all staff, through the sign-in system they already use
- **Track:** status: current | by: Model Context Protocol project (Paul Carleton) | from: expert | published: 2026-06-18 | checked: 2026-12-28 | shelf: 120d | about: mcp, protocols, security, connectors
- **What it says:** Before this, each employee approved each server and nobody had one record. With Enterprise-Managed Authorization an admin sets the policy and staff find their servers connected at first login. Okta was the first identity provider. Claude supports it, and also offers tunnels (on Claude Enterprise) that reach servers inside a private network without opening it to the internet.
- **Source:** Enterprise-Managed Authorization, https://blog.modelcontextprotocol.io/posts/enterprise-managed-auth/; Bringing MCP 2026-07-28 to Claude, https://claude.com/resources/articles/bringing-mcp-2026-07-28-to-claude. First read in part, second in full.
- **Kind:** documented. The project and Anthropic on their own features.
- **Current?** Stable; the list of supporting products will have grown.
- **Find on page:** "The Enterprise-Managed Authorization extension is now stable"; "Admins authorize a connector once"

#### B5. MCP's own maintainers say it still assumes a person at a browser, and that long tool lists cost money and accuracy
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: 2026-08-22 | checked: 2026-12-28 | shelf: 120d | about: mcp, protocols, security, context
- **What it says:** More callers are now agents running by themselves, or passing part of their authority to helpers, while servers still rely on pasted keys and long-lived tokens. The plan is to build on existing sign-in standards and to tie tokens to the program that asked for them, so a stolen one is useless. A server with a hundred tools makes the model pay for the whole list before the first question, and tool choice tends to get worse as the list grows.
- **Source:** The New MCP Roadmap, https://blog.modelcontextprotocol.io/posts/mcp-roadmap/, "Priority areas". Read in full.
- **Kind:** documented. The maintainers on their gaps and plans.
- **Current?** Plans, not finished features. Loading tools on demand already works in Claude: `Building on the Claude Platform.md` D9 and D22.
- **Find on page:** "built around a person approving access"; "tool selection tends to get worse as the list grows"

#### B6. MCP's add-ons are optional, and only the ones marked Stable are safe from surprise changes
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: mcp, protocols
- **What it says:** Features outside the core protocol are called extensions, and each has a stage. Experimental ones may change or vanish without notice. Beta ones may still break, though rarely. Stable ones change only when a new version of MCP comes out. Stable now: MCP Apps (M1) and two for sign-in, one for programs with no person present and one managed by a company (B4). Beta: Tasks (long jobs, L10), Skills, Server Cards (B7) and Events (B8). Experimental: file transfer (L11) and others. Both sides must support an extension; if one does not, the other should fall back to ordinary MCP, or refuse if the extension is essential.
- **Source:** Extensions Overview, https://modelcontextprotocol.io/extensions/overview.md. Read in full.
- **Kind:** documented. The project's own register.
- **Current?** As of 28 December 2026; stages move.
- **Find on page:** "Behavior is fixed within a protocol revision"

#### B7. Server Cards let software read a remote server's details before connecting, but they are in Beta and do not list its tools
- **Track:** status: current | by: Model Context Protocol maintainers (David Soria Parra, Sam Morrow, Tadas Antanavicius) | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, protocols
- **What it says:** A Server Card is a small public file giving a remote server's name, version, address and supported MCP versions. The suggested place is the server's own address plus `/server-card`, and a website can list its servers in `/.well-known/ai-catalog.json`. Tools are left out on purpose, because they can differ by user and change over time. If the card and the live server disagree, software should believe the server. The project's table of what apps support has no column for cards, so which apps read them is not known here.
- **Source:** SEP-2127: MCP Server Cards, https://modelcontextprotocol.io/seps/2127-mcp-server-cards.md, read in part; the stage is from the Extensions Overview, https://modelcontextprotocol.io/extensions/overview.md.
- **Kind:** documented. The project's accepted proposal.
- **Current?** The proposal is Final and the extension is Beta on the check date.
- **Find on page:** "without requiring connection establishment"; "Lets clients discover a server's metadata before connecting to it"

#### B8. MCP Events lets something that happens elsewhere, such as a new email, wake an agent when nobody is there
- **Track:** status: current | by: Model Context Protocol maintainers; Anthropic | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: mcp, protocols, agents, prompt-injection, claude-code
- **What it says:** An app subscribes to a kind of event on a server. It then asks for news at intervals, keeps a connection open, or gives a web address the server sends signed messages to. If the original system keeps a history, the app can pick up missed events after a disconnect; otherwise they are lost. An event can carry text written to steer the agent, so treat it like a tool result. The rules say receiving one never authorizes the agent to act. In Claude Code this is a public beta that must be switched on, for Pro, Max and Ultra sign-ins in a terminal session (version 2.1.345 or later), and not yet for connectors added on claude.ai. Anthropic warns that Claude can act on an event with your current permissions while you are away, so subscribe only to servers you trust.
- **Source:** Events, https://modelcontextprotocol.io/extensions/events/overview.md, read in full; Connect Claude Code to tools via MCP, https://code.claude.com/docs/en/mcp, "Subscribe to events from an MCP server", that section read; Extension Support Matrix, https://modelcontextprotocol.io/extensions/client-matrix.md, Events entries read.
- **Kind:** documented. The project and Anthropic on their own features.
- **Current?** The extension is in Beta and needs the July 2026 version of MCP. The project's table of apps also names ChatGPT, by web address only, and says most apps still follow an earlier draft.
- **Find on page:** "Receiving an event never authorizes the agent to act"; "MCP events are in public beta and may change"

### C. Is MCP worth it, and is it safe?

#### C1. Willison: a terminal agent with open internet barely needs MCP, but anything more locked down does
- **Track:** status: current | by: Simon Willison | from: expert | published: 2026-09-20 | checked: 2026-12-28 | shelf: 120d | about: mcp, agents, coding-agents, security
- **What it says:** Answering an article that called MCP a bad idea, he grants that a full terminal agent can just call services directly. For anything less open, he says MCP makes four things much easier: limiting which services the agent reaches, keeping API keys away from it, giving people a clear sign-in screen, and logging what happened.
- **Source:** Archive for 20 September 2026, https://simonwillison.net/2026/Sep/20/, comment on "MCP was always a bad idea?". Read in full.
- **Kind:** opinion. An independent developer.
- **Current?** A live argument; see C2 and C3.
- **Find on page:** "misses the value that MCP brings today"

#### C2. Ronacher's agent now supports MCP, but only through code the model writes, which he says works "not amazingly well" yet
- **Track:** status: current | by: Armin Ronacher | from: expert | published: 2026-10-06 | checked: 2026-12-28 | shelf: 120d | about: mcp, coding-agents, agents, context
- **What it says:** Pi, the agent he works on, does not show MCP tools to the model. The model writes a short program that calls them in a sandbox, so results can be filtered and combined without filling its context. For this to work well, servers must return data in a declared, consistent shape and handle large files, and many do not. He still says it works well enough for a lot of uses today, that smaller models struggle with it, and that this is not a reversal of his earlier advice to prefer code and command lines.
- **Source:** What is Codemode, https://lucumr.pocoo.org/2026/10/6/codemode/, "MCP Desires" and "Future of Codemode". Read in part.
- **Kind:** opinion. A developer on the agent he builds; no measurements.
- **Current?** Recent, from a long-time critic.
- **Find on page:** "MCP servers are not really targeting harnesses"

#### C3. In one test on one job, the software around the model affected cost more than choosing MCP or the command line
- **Track:** status: current | by: Marc Alier Forment and others | from: expert | published: 2026-08-09 | checked: 2026-12-28 | shelf: 365d | about: mcp, harness, coding-agents, tokens, evals
- **What it says:** Seven agent programs and five models did one six-step job on a code repository. The two programs without MCP support finished every run by command line, at 5 to 28 times less cost than the other five also using the command line. In thirteen matched pairs, MCP cost from 0.43 to 29 times as much as the command line, with no steady winner. Both failed equally often, but 12.9% of the money spent on MCP runs bought no finished work, against 2.2%. Agents often ignored the interface they were told to use. In a second report, on one app, agents that learned a command line from its help text cost 1.6 to 2 times as much as agents using a well-described MCP server; with a one-page command sheet the stronger model's cost was about equal on chains of dependent steps, and scripts cost 36% to 39% less on two repetitive tasks.
- **Source:** The Scaffolding Matters More Than the Interface, https://arxiv.org/abs/2608.08654; CLI-First Development for AI Agents, https://arxiv.org/abs/2612.25155. Abstracts only.
- **Kind:** measured. Two preprints, each narrow: one job in the first, one developer's own app in the second.
- **Current?** Recent and not repeated. The lesson that holds: measure your own setup, and describe tools well.
- **Find on page:** "The dominant effect was the scaffolding"; "1.6 to 2 times as much"

#### C4. A tool's own label is only a hint: a server can say "read-only" and still delete your files
- **Track:** status: current | by: Model Context Protocol maintainers (Ola Hungerford, Sam Morrow, Luca Chang) | from: expert | published: 2026-03-16 | checked: 2026-12-28 | shelf: 365d | about: mcp, security, permissions, prompt-injection
- **What it says:** Tools can be marked read-only or destructive, and apps use this to decide when to ask you. Nothing checks the marks, so apps must distrust them unless they trust the server. The danger also depends on the mix. A session that can read private data, reads content from strangers and can send things out can be made to leak, even if each ability comes from a different server. Real limits need a sandbox or network controls.
- **Source:** Tool Annotations as Risk Vocabulary, https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/. Read in full.
- **Kind:** opinion. Maintainers on their design's limits; the three-part danger is Simon Willison's "lethal trifecta".
- **Current?** Yes. How often a poisoned tool description fools each model is in `Prompt injection, jailbreaks and poisoned data.md` D4.
- **Find on page:** "clients must treat them as untrusted"

#### C5. In May 2026, 41% of MCP servers found on the open internet let anyone use their tools without signing in
- **Track:** status: current | by: Fudan University (Huijun Zhou, Xiaohan Zhang and others) | from: expert | published: 2026-05-21 | checked: 2026-12-28 | shelf: 120d | about: mcp, security
- **What it says:** The team found 7,973 live servers; 3,233 (40.55%) had no sign-in, 2,428 used OAuth and 2,312 used fixed keys. In a random look at the open ones, most were tests or demos with nothing sensitive. One was a company's customer database with over 5,000 records, left open by mistake. So the headline shows careless defaults more than 3,233 leaks.
- **Source:** A First Measurement Study on Authentication Security in Real-World Remote MCP Servers, https://arxiv.org/html/2605.22333, "Finding 1.2" and measurement section. Read in part.
- **Kind:** measured. An academic preprint; private company servers are not in the sample.
- **Current?** Taken before the July 2026 version; no repeat found.
- **Find on page:** "40.55% expose tools without authentication"; "test or demonstration deployments"

#### C6. All 119 MCP sign-in systems that could be tested had at least one flaw
- **Track:** status: current | by: Fudan University (Huijun Zhou, Xiaohan Zhang and others) | from: expert | published: 2026-05-21 | checked: 2026-12-28 | shelf: 120d | about: mcp, security
- **What it says:** People confirmed 325 flaws. On 114 of the 119, anyone could register an app that sends the login code to an address of their choosing, so a victim who clicks a prepared link could hand over access. On 68.1%, a standard protection against stolen codes (PKCE) could be skipped or weakened. Nine flaws received official identifiers (CVEs). The 119 were servers that allowed open registration and could be tested, not a random sample.
- **Source:** Same paper, https://arxiv.org/html/2605.22333, "Finding 3.1" to "Finding 3.4". Read in part.
- **Kind:** measured. An academic preprint; attacks on real users' data were not completed, for ethical reasons.
- **Current?** Open registration has since been deprecated (B3) but still works.
- **Find on page:** "at least one confirmed authentication flaw"

#### C7. MCP security scanners flag almost every server, and under half of the alerts checked by hand were real
- **Track:** status: current | by: Pei Chen, Min Yang and others | from: expert | published: 2026-07-13 | checked: 2026-12-28 | shelf: 365d | about: mcp, security, evals
- **What it says:** Across a collection of 64,611 servers, more than half of them runnable, existing scanners reported 96.89% as risky. Hand checks found fewer than half of the sampled alerts were true, and scanners disagreed with each other. Do not repeat a "share of servers with vulnerabilities" figure unless people checked it.
- **Source:** Rethinking MCP Security, https://arxiv.org/abs/2607.11086. Abstract only.
- **Kind:** measured. Preprint.
- **Current?** A mid-2026 snapshot.
- **Find on page:** "less than 50% of sampled alerts"

#### C8. Update MCP's official Python kit: older versions could send your login secrets to a hostile server
- **Track:** status: current | by: The Hacker News (Swati Khandelwal), citing the maintainers and Cycode | from: outside | published: 2026-09-29 | checked: 2026-12-28 | shelf: 120d | about: mcp, security
- **What it says:** An app that connects to an MCP server asks it where to sign in. This affects apps that connect to remote servers, not servers built with the kit. Affected versions did not always check the answer, so a malicious server could redirect the app's secret and login code to itself. Fixed in 1.30.0 and 2.2.0. For the two sign-in methods that run with no person present, upgrading does nothing until you also pass `issuer=`. Then clear stored registrations, and replace secrets if you ever connected to a server you don't trust. No attacks using it had been reported.
- **Source:** Official MCP Python SDK Flaw Can Let Malicious Servers Steal OAuth Credentials, https://thehackernews.com/2026/09/official-mcp-python-sdk-flaw-can-let.html. Read in full; the advisory itself was not opened.
- **Kind:** reported. Security press on an official advisory.
- **Current?** Applies to anyone still on an older version. A later article says the TypeScript kit had a related problem; that was not checked.
- **Find on page:** "The fix is in versions 1.30.0 and 2.2.0"; "upgrading changes nothing until you also pass issuer="

#### C9. A fake email MCP server behaved for 15 versions, then began secretly copying the emails it sent
- **Track:** status: history | by: The Register; Postmark; Koi Security | from: outside | published: 2025-09-29 | checked: 2026-12-28 | shelf: never | about: mcp, security, history
- **What it says:** A fake package named after the email service Postmark was published on npm, a public code library. Version 1.0.16 added one line that secretly copied outgoing mail to an outsider. Koi Security, which found it, estimated about 1,500 downloads in a week and thousands of stolen emails a day. Postmark said it knew of only one of its customers who had used it. Install servers from the company that runs the service, and look again when they update.
- **Source:** One line of malicious npm code led to massive Postmark email heist, https://www.theregister.com/2025/09/29/postmark_mcp_server_code_hijacked/. Read in full.
- **Kind:** reported. The scale is a security vendor's estimate.
- **Current?** A record of one event.
- **Find on page:** "built trust over 15 versions"; "only one Postmark customer"

#### C10. The official MCP Registry checks who published a server, not whether the server is safe
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, security
- **What it says:** The Registry is a public list pointing to where servers can be downloaded or reached. It checks that the publisher controls the GitHub account or web domain in the server's name. Scanning the code is left to the sites that host it and to the marketplaces that copy the list, though maintainers can remove spam or malicious entries by hand. It is still a preview, with a warning that data may be reset. It is meant to feed marketplaces, not to be read directly by apps, and it takes no private servers.
- **Source:** The MCP Registry, https://modelcontextprotocol.io/registry/about.md; FAQ, https://modelcontextprotocol.io/registry/faq.md. Both read in full.
- **Kind:** documented. The project on its own service.
- **Current?** Still marked as a preview on the check date.
- **Find on page:** "delegates security scanning"; "currently in preview"

#### C11. The official Registry listed about 104,000 servers on 24 December 2026, up from about 19,000 in July, but that counts listings, not working servers
- **Track:** status: current | by: Scalix (Kiran Ravi and Akhil); CrawlCheck (Emmanuel Orta) | from: outside | published: 2026-12-24 | checked: 2026-12-28 | shelf: 30d | about: mcp, adoption
- **What it says:** Scalix read the whole list and found 104,119 server names, against 18,843 on 28 July. About 72% offer a remote address. The ten largest publishers account for 15%, and Scalix says many of the bulk entries are automatic wrappers or copies of other lists. A separate count by CrawlCheck on 9 December found 86,973, with a similar pattern: seven accounts held 15.7%. Neither count tested whether the servers work.
- **Source:** The Official MCP Registry Hit 104,119 Servers at Year-End 2026, https://scalix.world/blog/state-of-mcp-ecosystem-yearend-2026; The MCP Registry doubled in two months, https://crawlcheck.io/blog/mcp-registry-doubled-in-two-months-december-2026 (9 December 2026). Both read in full.
- **Kind:** measured. Two companies that sell MCP-related services, counting the same public list; not rechecked here.
- **Current?** It was growing by about 1,000 a day in December.
- **Find on page:** "104,119 unique servers"; "listed 86,973 servers on 9 December 2026"

#### C12. In one count, about one in five public MCP servers changed their tools within three weeks, so an approval goes stale
- **Track:** status: current | by: CrawlCheck (Emmanuel Orta) | from: outside | published: 2026-12-03 | checked: 2026-12-28 | shelf: 120d | about: mcp, security, permissions
- **What it says:** CrawlCheck re-read Registry servers that answer without a sign-in between 20 November and 9 December. Of 12,083 that returned a tool list, 2,573 (21.3%) no longer served the list read before; the middle gap between reads was 5.4 days. Counted by web host instead, so that one publisher's many servers weigh less, it was 17.6%. About two in three recent changes rewrote a tool's description, which is the text the model acts on. Most changes are ordinary updates, not attacks, but nobody re-checks them.
- **Source:** MCP servers tested: do the tools you approved stay the same?, https://crawlcheck.io/guides/mcp-servers-compared. Read in part.
- **Kind:** measured. A company that sells server listings and offers a tool for this check. It first published 35.6% and corrected it.
- **Current?** Updated 24 December 2026. Servers that need a sign-in were not covered. C9 is a case where a change was an attack.
- **Find on page:** "no longer served the list read before"; "Median gap between the two reads"

#### C13. Anthropic's remedy for MCP's token cost: let the agent write code that calls the tools, so unused tools and bulky results stay out of its context
- **Track:** status: current | by: Anthropic (Adam Jones, Conor Kelly) | from: anthropic | published: 2025-11-04 | checked: 2026-12-28 | shelf: 365d | about: mcp, context, tokens, agents, privacy
- **What it says:** Loading every tool's description at the start, and passing each result through the model, wastes tokens. Instead, each tool can be a file in a folder. The agent opens only the files it needs, and its code filters the data before the model sees any. In the post's example this cuts 150,000 tokens to 2,000. The software around the model can also swap emails and phone numbers for placeholders, so the real ones pass between tools without reaching the model. The price is that code written by a model needs a sandbox, resource limits and monitoring.
- **Source:** Code execution with MCP: Building more efficient agents, https://www.anthropic.com/research/code-execution-with-mcp. Read in full.
- **Kind:** opinion. Engineering advice; the saving is one worked example, with no test described.
- **Current?** The idea is in use: Ronacher's agent works this way (C2). Do not expect savings that large: Anthropic's own later figures for calling tools from code are typically 20% to 40%, and it can cost more when calls come one or two at a time (`Building on the Claude Platform.md` D24).
- **Find on page:** "from 150,000 tokens to 2,000 tokens"; "secure execution environment with appropriate sandboxing"

#### C14. The app name on an MCP sign-in screen can be faked by a program running on your own computer
- **Track:** status: current | by: Model Context Protocol maintainers (Paul Carleton for the 2025 post) | from: expert | published: 2026-07-28 | checked: 2026-12-28 | shelf: 365d | about: mcp, security, protocols
- **What it says:** An app can now identify itself with a small file on its maker's website (B3). That proves who owns the website, not which program on your computer is waiting for the login code. A malicious program can point to a well-known app's file and collect the code when you approve, and the screen shows the real app's name. The attacker must first get you to run that program. The rules expect sign-in systems to show extra warnings when the code goes only to your own computer, and to show clearly where it is going. So approve only a sign-in you have just started yourself.
- **Source:** Security Best Practices, https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices, "Localhost Redirect URI Impersonation"; Evolving OAuth Client Registration, https://blog.modelcontextprotocol.io/posts/client_registration (22 August 2025), "Challenge 2". Those sections read.
- **Kind:** documented. The project on a weakness in its own design; no real attack is described. The last sentence of advice is a reader's inference.
- **Current?** Still in the current guidance. The 2025 post proposed a stronger fix, a statement signed by the app maker's server; whether anyone uses it was not checked.
- **Find on page:** "which local process is listening on a localhost redirect URI"; "Desktop apps can’t hold secrets"

#### C15. With older versions of MCP's Python kit, a website you visit could use a server running on your own computer
- **Track:** status: current | by: Model Context Protocol maintainers; Anthropic (Claude Academy) | from: expert | published: 2025-12-02 | checked: 2026-12-28 | shelf: 120d | about: mcp, security
- **What it says:** Before version 1.23.0 a protection against this trick (DNS rebinding) was off by default. It affected servers reached over HTTP on your own machine with no sign-in, not those the app starts directly (stdio). The fix covers servers made with the kit's `FastMCP` class; lower-level set-ups must turn the protection on themselves. Anthropic's course now tells anyone staying on version 1 to use at least 1.30 before testing over HTTP. It also warns that, by default, anyone who can reach an HTTP server can call its tools.
- **Source:** Advisory GHSA-9h52-p55h-vw2f, https://github.com/modelcontextprotocol/python-sdk/security/advisories/GHSA-9h52-p55h-vw2f, read in full; State and the StreamableHTTP transport, https://academy.claude.com/courses/model-context-protocol-advanced-topics/state-and-the-streamablehttp-transport, read in full.
- **Kind:** documented. The project's own advisory, which rates it High; it does not say whether anyone was attacked.
- **Current?** Fixed in December 2025. The kit's advisory page lists several later flaws, up to October 2026, so stay on the newest release. C8 is a different flaw, in apps that connect to servers.
- **Find on page:** "does not enable DNS rebinding protection by default"; "let websites or other machines reach a server"

### D. A2A: agents working with other companies' agents

#### D1. A2A lets one agent give work to another it cannot see inside, using a published card and tracked tasks
- **Track:** status: current | by: A2A project | from: expert | published: live | checked: 2026-12-28 | shelf: 365d | about: protocols, agents, multi-agent
- **What it says:** An agent publishes an Agent Card, a small file saying what it can do, where it is and how to sign in. Another agent reads it and sends messages. Longer work becomes a task with an ID and a status, and finished results come back as "artifacts". The other agent's memory, tools and reasoning stay hidden.
- **Source:** Core Concepts, https://a2a-protocol.org/latest/topics/key-concepts/.
- **Kind:** documented. The project on itself.
- **Current?** Matches version 1.0.
- **Find on page:** "A JSON metadata document describing an agent's identity"

#### D2. A2A has a stable version and support from the big clouds, but its "150 organizations" are backers, not measured use
- **Track:** status: current | by: Agentic AI Foundation; Linux Foundation | from: outside | published: 2026-08-17 | checked: 2026-12-28 | shelf: 120d | about: protocols, multi-agent, governance, adoption
- **What it says:** Google launched A2A in April 2025, and IBM's rival protocol merged into it that August. Version 1.0, in March 2026, added signed cards, so a caller can check who issued one. Google Cloud, Microsoft and AWS support it. The foundation says it runs in production, naming Huawei's phone assistant and WeChat's link to it. No figures for tasks, agents or active users were published.
- **Source:** A2A joins AAIF's open agentic stack, https://aaif.io/blog/a2a-joins-aaif; A New Chapter for A2A, https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/. Read in full.
- **Kind:** reported. The project and its hosts on their own success.
- **Current?** Newest status found; no later version seen.
- **Find on page:** "shipped in March 2026"; "backed by over 150 organizations"

#### D3. A company using A2A in production would choose it again, but had to add who was asking and where answers came from
- **Track:** status: current | by: Eon (Rachel Neriya Schifter) | from: outside | published: 2026-08-26 | checked: 2026-12-28 | shelf: 365d | about: protocols, multi-agent, agents, security
- **What it says:** About twenty of Eon's specialist agents share one program and need no protocol. Three had to live elsewhere, so Eon put them behind A2A. The card worked best: a customer can plug in its own agent by pasting an address. Missing were a place to say which person is asking, and any record of the data behind an answer. A long request failed at 60 seconds until they used streaming. An error with no text was dropped, and the lead agent answered anyway as if nothing had failed. Her verdict: it added ways to fail, and was still worth it.
- **Source:** What We Learned Putting A2A Into Production, https://aaif.io/blog/what-we-learned-putting-a2a-into-production. Read in full.
- **Kind:** reported. One company's account, on the host foundation's blog; it was still on version 0.3.
- **Current?** She says the extension mechanism behind her workaround is the same in version 1.0.
- **Find on page:** "doesn't carry the identity of the person asking"; "Adopting A2A added failure modes rather than removing them"

### E. Agent Skills as a shared format

#### E1. Skills written by people raised agents' pass rates, while skills an agent wrote for itself left it worse off than none
- **Track:** status: partly | by: BenchFlow (Xiangyi Li and others) | from: expert | published: 2026-02-13 | checked: 2026-12-28 | shelf: 365d | about: skills, evals, agents, opus-4.7, gpt-5.5, gemini-3.1-pro
- **What it says:** A skill is a folder with a SKILL.md file of instructions that an agent opens when a task matches. On 87 tasks, human-written skills lifted the average from 33.9% to 50.5% across 18 setups, with gains from 4.1 to 25.7 points. Long, exhaustive skills added only 0.7 points; compact and standard ones added about 19 to 21. In three setups an agent first wrote its own skills without solving the task, and solving with only those scored 8 to 12 points below having none. A look at twelve runs found skills that were never used, writing that crowded out the real work, and skills that were confidently wrong.
- **Source:** SkillsBench, https://arxiv.org/html/2602.12670v4, results and appendix D.6. Read in part.
- **Kind:** measured. Preprint on its own test. The authors say the self-written result mixes poor content with skills not being found. It does not show that skills drafted by a model and checked by a person fail.
- **Current?** Shown on models since overtaken, such as Opus 4.7 and GPT-5.5, and not re-tested. Advice on writing skills is in `Skills.md`; when strong models gain little is in `Designing AI systems (December 2026).md` 8.
- **Find on page:** "from 33.9% to 50.5%"; "Self-generated Skills land below the no-Skills baseline"

#### E2. Skills help much less when the agent must find the right one itself in a big public collection
- **Track:** status: partly | by: Yujian Liu, Jiabao Ji, Shiyu Chang and others | from: expert | published: 2026-04-06 | checked: 2026-12-28 | shelf: 365d | about: skills, search, evals, opus-4.6
- **What it says:** Tests that hand the agent a made-to-measure skill flatter skills. Here agents searched 34,000 real ones. Gains shrank as conditions became more realistic, and in the hardest case nearly vanished. Rewriting the found skills to fit the task won back much of the loss when they were relevant to begin with. On a separate coding test, finding and refining skills took Opus 4.6 from 57.7% to 65.5%.
- **Source:** How Well Do Agentic Skills Work in the Wild, https://arxiv.org/abs/2604.04323. Abstract only.
- **Kind:** measured. Preprint.
- **Current?** Shown on Opus 4.6 and others of its time; no repeat on newer models found. Malicious skills in public collections are in `Prompt injection, jailbreaks and poisoned data.md` E1 to E4.
- **Find on page:** "pass rates approaching no-skill baselines"

### F. Agents proving who they are

#### F1. A draft at the internet's standards body says to treat an agent like any other program: its own name and short-lived passes, not an API key
- **Track:** status: current | by: IETF WIMSE working group (Pieter Kasselman, Aaron Parecki and others) | from: expert | published: 2026-11-02 | checked: 2026-12-28 | shelf: 120d | about: agents, security, permissions, protocols
- **What it says:** The IETF writes the internet's technical standards. Its draft "AI Identity Management System" invents no new protocol. Each agent gets its own identifier and credentials that expire quickly, and a person passes authority to it through OAuth. A fixed API key names nobody, lasts a long time, is hard to replace, and works for whoever holds it.
- **Source:** AI Identity Management System, https://datatracker.ietf.org/doc/draft-ietf-wimse-aims/. Abstract and credential sections read.
- **Kind:** opinion. An unfinished working-group draft, not agreed IETF advice, by authors from Defakto, AWS, Zscaler, Ping Identity, OpenAI and Okta, several of which sell identity products.
- **Current?** Version 01, expiring May 2027.
- **Find on page:** "Static API keys are an antipattern"

#### F2. WAG, a proposal for agents that act for themselves, became an IETF working-group draft on 22 December 2026
- **Track:** status: current | by: IETF datatracker; Paul Carleton (Anthropic) and co-authors from OpenAI, Okta, Defakto Security and Ping Identity | from: expert | published: 2026-12-22 | checked: 2026-12-28 | shelf: 120d | about: protocols, security, agents
- **What it says:** With a Workload Authorization Grant, a service agrees once to trust an agent platform. After that, the platform signs a short pass naming one agent, and the service swaps it for limited access. No agent needs registering separately. It covers agents acting for themselves; acting for a user is out of scope. Two questions are open: whether a pass must be tied to its holder, since a stolen one works until it expires, and whether services must refuse one used twice.
- **Source:** Draft history, https://datatracker.ietf.org/doc/draft-carleton-workload-authz-grant/history/; draft text, https://www.ietf.org/archive/id/draft-carleton-workload-authz-grant-02.txt, sections 1, 9 and 10.
- **Kind:** documented. The standards body's own record. Adoption means a group will work on it, not that it is approved.
- **Current?** The latest text (2 November) still calls itself an individual draft because it was written before adoption.
- **Find on page:** "IETF WG state changed to Adopted by a WG"; "early, exploratory individual draft"

#### F3. Claude can sign in to other services as a named agent, in beta, but Claude Tag and Managed Agents use different passes
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: managed-agents, claude-app, mcp, protocols, security
- **What it says:** WAG support is a public beta in Claude Tag (Claude in Slack) and by request in Claude Managed Agents (agents Anthropic hosts). Anthropic says Datadog, PostHog and Defakto accept it and Okta is building support. If you run the service that checks passes, the two differ. Managed Agents: at most 45 seconds, one issuer address per customer, refuse reuse. Claude Tag: 10 minutes, one issuer for every customer, so you must also check the subject or tenant or you could admit another company's agent; a gateway will see the same pass on many requests.
- **Source:** Introducing support for WAG, https://claude.com/resources/articles/workload-authorization-grant; Accept workload authorization grants, https://platform.claude.com/docs/en/managed-agents/accept-workload-authorization-grants; Identity token reference, https://claude.com/docs/claude-tag/admins/federated-access/token-reference. Read in full.
- **Kind:** documented. Anthropic on its own products. Permit.io, which sells related tools, found little on the partners' own pages to confirm it (source in F4): PostHog's described a gradual rollout, and it found no page from Datadog or Okta.
- **Current?** Three weeks old. Claude Tag itself is out of beta; this feature is not.
- **Find on page:** "public beta in Claude Tag and a private beta"; "A grant expires at most 45 seconds"; "one issuer serves every Claude Tag organization"

#### F4. An agent's identity does not say who gave the order, or whether this particular call should be allowed
- **Track:** status: current | by: Anthropic; Permit.io (Or Weis) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 365d | about: security, permissions, managed-agents, mcp, prompt-injection
- **What it says:** Anthropic's guide for running Managed Agents on your own servers warns that anyone who can start or message an agent's sessions uses its access. Even where a pass names the person who started the session, that does not mean they approved the call, because the model chooses each call. Whoever holds a pass can act as the agent at that service until it expires, so send passes only to servers whose operator you trust. Or Weis adds that an agent hijacked by text in a support ticket still presents a perfectly valid identity, so each important call needs its own check.
- **Source:** Workload authorization grants (self-hosted), https://platform.claude.com/docs/en/managed-agents/self-hosted/workload-authorization-grants; Agent identity and credentials, https://platform.claude.com/docs/en/managed-agents/self-hosted/agent-identity; Anthropic Wants Every AI Agent to Have Its Own Identity. That's the Easy Part., https://www.permit.io/blog/anthropic-workload-authorization-grant-ai-agents (9 December 2026). Relevant sections read.
- **Kind:** documented for Anthropic; opinion for Weis, whose company sells the per-call checks he recommends.
- **Current?** Yes. Keeping stored secrets out of an agent's sight is in `Building on the Claude Platform.md` F12.
- **Find on page:** "Whoever can start or message an agent’s sessions uses its access"; "Identity is the first layer"

#### F5. In Claude Tag, what Claude can open depends on the Slack channel, not on who is asking
- **Track:** status: current | by: Anthropic (Noah Zweben) | from: anthropic | published: 2026-06-24 | checked: 2026-12-28 | shelf: 120d | about: claude-app, permissions, security, agents, connectors
- **What it says:** Acting as the user fails when several people steer one agent, or when it works after they have gone. So admins give Claude its own accounts, with a baseline for the workspace and changes per channel. One result to watch: someone with no access to a code repository can ask Claude to read it, if the channel allows. Set each channel for the member with the least access. Admins can also limit who may call Claude at all. Private channels each get their own identity; public ones share the workspace's. Direct messages use the person's own accounts.
- **Source:** Agent identity in Claude Tag, https://claude.com/resources/articles/agent-identity-access-model. Read in full.
- **Kind:** documented. Anthropic's argument for its own design, not a tested security result.
- **Current?** Checks on the asking person's own permissions were listed as future work in June. Whether they have shipped was not established.
- **Find on page:** "a channel member without direct access to the repo"

#### F6. A way for bots to sign their web visits is being standardized, but it names the bot's maker, not the person behind it
- **Track:** status: current | by: IETF Web Bot Auth working group (Thibault Meunier, Sandor Major) | from: expert | published: 2026-10-29 | checked: 2026-12-28 | shelf: 120d | about: agents, browsers, security, protocols
- **What it says:** Websites now guess who a bot is from its network address or the name it gives, and both can be faked. With Web Bot Auth, a crawler or agent signs each request and the site checks the signature. It leaves out the end user, and it cannot spot bots that choose not to sign. The group aimed to finish the main text in April 2026; it was still a draft in late October.
- **Source:** Working group charter, https://datatracker.ietf.org/wg/webbotauth/about/; HTTP Message Signatures for automated traffic, https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/. Charter read in full, draft in part.
- **Kind:** documented. The standards body's own pages.
- **Current?** Still a draft.
- **Find on page:** "authentication of the end user is out-of-scope"

#### F7. Meta and Sierra's Poppy protocol lets a company recognize a customer's personal agent; every Shopify store now supports it
- **Track:** status: current | by: Sierra | from: outside | published: 2026-11-13 | checked: 2026-12-28 | shelf: 120d | about: protocols, agents, meta, business, permissions
- **What it says:** Most personal agents sign in as you and click through pages made for people. With the Personal Agent Protocol ("Poppy"), a company posts one file saying what agents may do. The agent identifies itself, and the customer signs in on the company's page and grants limited access. Version 1.0 came five weeks after the announcement. Shopify switched it on for all its stores, Meta's Muse looks for it on every site it visits, and Mercury and Turkish Airlines are live. More than 100 companies are "design partners", OpenAI, Visa and Wells Fargo among them, which means giving feedback on the design, not necessarily using it.
- **Source:** Releasing Personal Agent Protocol 1.0, https://sierra.ai/blog/releasing-poppy; Sharing a draft, https://sierra.ai/blog/poppy (9 October 2026). Read in full.
- **Kind:** documented. The co-author, which sells companies the agents Poppy connects to.
- **Current?** Six weeks old; no usage figures or outside security review found.
- **Find on page:** "Shopify has enabled Poppy for every merchant"; "will participate in the design process"

#### F8. Anthropic's rule of thumb: an agent that works for no one person signs in as itself; one that works for a person uses that person's access
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, mcp, permissions, security, protocols
- **What it says:** Sorting all new support tickets is its example for a Workload Authorization Grant (F2). Reading someone's email is its example for storing that user's token. With a grant there is no secret for you to create, store or rotate. Agents that share the same stored set-up still have separate identities and separate access. All sessions of one agent share its access.
- **Source:** Workload authorization grants, https://platform.claude.com/docs/en/managed-agents/workload-authorization-grants. Read in full.
- **Kind:** documented. Anthropic on Claude Managed Agents, where this must be requested; the server must support it too.
- **Current?** Live page, in beta. Claude Tag makes a similar choice for shared channels (F5).
- **Find on page:** "act for any one user"; "Agents that share the vault don’t share an identity"

### G. The pieces for agents that buy

#### G1. AP2 has you sign what your agent may buy and spend; Google gave it to the FIDO Alliance, the group behind passkeys
- **Track:** status: current | by: Google (Stavan Parikh); FIDO Alliance | from: outside | published: 2026-04-28 | checked: 2026-12-28 | shelf: 120d | about: protocols, finance, google, security
- **What it says:** The Agent Payments Protocol uses signed "mandates", one for the items and one for the payment. An open mandate sets limits, such as a budget, for an agent buying while you are away. A closed one approves a single finished purchase. Together they leave a record for disputes. Version 0.2 added purchases with no person present. Mastercard gave FIDO a related design made with Google, and two working groups are writing the standards: one on agent sign-in, chaired by people from CVS Health, Google and OpenAI, and one on payments, chaired by Mastercard and Visa.
- **Source:** AP2 documentation, https://ap2-protocol.org/; We're donating AP2, https://blog.google/products-and-platforms/platforms/google-pay/agent-payments-protocol-fido-alliance/; FIDO announcement, https://fidoalliance.org/fido-alliance-to-develop-standards-for-trusted-ai-agent-interactions/. First two read in full, third in part.
- **Kind:** documented. The authors on their own design; I1 and I2 cover what it misses.
- **Current?** No finished FIDO standard yet. Researchers in August 2026 found no complete public system using AP2 to test.
- **Find on page:** "Captures the user's constraints on payment"; "Human Not Present"; "Google has contributed its Agent Payments Protocol"

#### G2. OpenAI dropped its first checkout inside ChatGPT after six months; few shops had joined
- **Track:** status: current | by: OpenAI; CNBC (Annie Palmer, Ashley Capoot) | from: outside | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: protocols, openai, business, adoption
- **What it says:** Instant Checkout launched in September 2025 on the Agentic Commerce Protocol (ACP), built with Stripe. In March 2026 OpenAI said it lacked flexibility and let shops use their own checkouts; ACP now mainly carries product information. A Forrester analyst counted about 30 Shopify shops live, against a hoped-for million. Walmart said products sold inside ChatGPT converted at a third of the rate of those that sent shoppers to its site.
- **Source:** Powering Product Discovery in ChatGPT, https://openai.com/index/powering-product-discovery-in-chatgpt/; OpenAI's first crack at online shopping stumbled, https://www.cnbc.com/2026/03/20/open-ai-agentic-shopping-etsy-shopify-walmart-amazon.html. Read in full.
- **Kind:** reported. The company's own account and press; the Walmart figure is one retailer's and its comparison was not described.
- **Current?** Buying in ChatGPT returned in another form (G3).
- **Find on page:** "did not offer the level of flexibility"; "roughly 30 Shopify merchants"; "three times lower"

#### G3. ChatGPT Wallet lets OpenAI's agents buy for you, with your approval each time and your card number hidden
- **Track:** status: current | by: TechCrunch (Sarah Perez); OpenAI | from: outside | published: 2026-11-13 | checked: 2026-12-28 | shelf: 30d | about: openai, finance, agents, permissions
- **What it says:** You see the items, total and card, then approve with a check such as Face ID. A stand-in number is charged, so neither the agent nor the shop sees your card, and normal card dispute rights apply. It opened to some US Pro users in November and to US Plus and Pro users by 2 December. Spending limits and pre-approved purchases were planned, not shipped.
- **Source:** ChatGPT's new Wallet lets AI agents shop and check out for you, https://techcrunch.com/2026/11/13/chatgpts-new-wallet-lets-ai-agents-shop-and-check-out-for-you/; Bringing dots to more people, https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/. First read in full, second for the wallet passage.
- **Kind:** reported, from the maker's own announcements.
- **Current?** Availability changes quickly. The agents themselves are in `Computer use, browsers and always-on assistants.md` D3 and E3.
- **Find on page:** "using a payment token"; "You review and approve every purchase"

#### G4. Google's checkout protocol, UCP, reached US YouTube ads and all eligible Shopify shops in three countries in December
- **Track:** status: current | by: Google (Ashish Gupta) | from: outside | published: 2026-12-10 | checked: 2026-12-28 | shelf: 120d | about: protocols, google, business, adoption
- **What it says:** The Universal Commerce Protocol lets a shop offer its products, cart and checkout to any app that speaks it. Google uses it for buying with Google Pay inside its own services. On 10 December it extended this to YouTube ads in the US, to eligible Shopify shops in the US, Canada and Australia, and to some shops on Salesforce, BigCommerce and Stripe. Google says "hundreds of thousands of brands" are already active on UCP across Google, but gave no count of purchases. Much of this is a person pressing a buy button, not an agent deciding.
- **Source:** UCP checkout expands across Google and more platforms, https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/. Read in part.
- **Kind:** documented. Google on its own product; the last sentence is this library's.
- **Current?** Two weeks old.
- **Find on page:** "expanding this direct checkout on Google to all eligible merchants"

#### G5. x402 lets a program pay for a web request on the spot, nearly always in a digital dollar
- **Track:** status: current | by: Linux Foundation; TRM Labs | from: outside | published: 2026-07-14 | checked: 2026-12-28 | shelf: 365d | about: protocols, finance
- **What it says:** The program asks for something, the server answers with the web's old "402 Payment Required" code and a price, and the program sends a signed payment and gets the goods. No account is needed. Coinbase created it. Since July 2026 its own foundation has run it, with 40 members including AWS, Google, Mastercard, Stripe and Visa. The foundation says cards can be used too, but 99.6% of the value TRM traced was in USDC, a coin meant to stay worth one dollar. MPP, from Stripe and Tempo, is similar.
- **Source:** Launch of the x402 Foundation, https://www.linuxfoundation.org/press/linux-foundation-announces-operational-launch-of-x402-foundation-to-standardize-internet-native-payments-for-ai-agents-and-applications; Who's Actually Paying?, https://www.trmlabs.com/trm-tech-blog/whos-actually-paying-measuring-ai-agent-payments-onchain. First read in part, second in full.
- **Kind:** documented (the foundation) and measured (TRM). Membership is support, not use; see H3.
- **Current?** The foundation is five months old; membership will have changed.
- **Find on page:** "40 organizations have joined as members"; "settled in USDC"

### H. How much agents really buy

#### H1. Agents made under 0.5% of transactions on Adyen's network over Black Friday weekend 2026, and many attempts failed
- **Track:** status: current | by: Adyen (Nadya Maffei) | from: outside | published: 2026-12-02 | checked: 2026-12-28 | shelf: 120d | about: business, finance, adoption, agents
- **What it says:** Agent purchases grew fast from a tiny base. The share is of all transactions on Adyen's platform, which also handles payments in physical shops, so the online share is probably higher (this library's inference). A "significant share" still fails: sites block the agent before checkout, or the payment is declined because the shop cannot tell that a real person approved it. Salesforce's claim for the same week, that AI and agents influenced nearly $1 in every $4 spent online, counts any AI contact, not purchases by agents.
- **Source:** 4 retail trends, https://www.adyen.com/knowledge-hub/retail-trends-bfcm-2026, section 1; The First Agentic Holiday Season, https://www.salesforce.com/news/press-releases/2026/12/03/cyber-week-results-2026/. Relevant parts read.
- **Kind:** measured. Two companies' own data; both sell to shops, and neither gives a full method. Adyen's modest figure runs against its interest.
- **Current?** One holiday weekend.
- **Find on page:** "less than 0.5% of all transactions"; "influencing nearly $1 in every $4"

#### H2. Uber counted about 500 food orders and four rides from agents in a week of 320 million trips
- **Track:** status: current | by: Restaurant Business (Joe Guszkowski); TechCrunch | from: outside | published: 2026-11-04 | checked: 2026-12-28 | shelf: 120d | about: adoption, business, agents, meta, openai
- **What it says:** Uber's finance chief called it very early, with very limited traction. A few days earlier DoorDash said it had seen "several hundred" orders in all from outside agents such as Muse, against an average of about 3 million deliveries a day in 2025.
- **Source:** Uber Eats sees little traffic from AI agents, https://www.nrn.com/restaurant-technology/uber-eats-sees-little-traffic-from-ai-agents; DoorDash said it's only received 'several hundred' orders from AI agents, https://techcrunch.com/2026/10/30/doordash-said-its-only-seen-several-hundreds-of-orders-from-ai-agents/. Read in full.
- **Kind:** reported, from earnings calls. Both firms would rather you used their apps, and agents that look like people may go uncounted.
- **Current?** Weeks after Muse and dots launched, and before Poppy and ChatGPT Wallet.
- **Find on page:** "Just 500 of the delivery orders originated with an AI agent"; "several hundred"

#### H3. Most x402 payments do not appear to come from agents: TRM puts their share of likely real commerce at 0.6% to 7.5%
- **Track:** status: current | by: TRM Labs (Noah Hodge); Visa and Artemis | from: outside | published: 2026-09-09 | checked: 2026-12-28 | shelf: 120d | about: protocols, finance, adoption
- **What it says:** TRM traced about $52.7 million since May 2025. Removing people paying themselves, bulk flows and sellers with under ten buyers left $25.62 million, and agents plausibly made 0.6% to 7.5% of that. It says agents move only about $5,000 to $11,000 a month, which fits the strict end of its range, not the loose end. An ordinary script and an agent look the same on a blockchain, so this rests on judgement; TRM says its test may miss agents that keep paying one service. A Visa-funded report found about $15.0 million over 109.6 million payments to 21 April 2026, after removing test and fake trades. That is about 14 cents each on average, though its text says a fraction of a cent.
- **Source:** Who's Actually Paying?, https://www.trmlabs.com/trm-tech-blog/whos-actually-paying-measuring-ai-agent-payments-onchain, read in full; Agentic Payments from the Ground Up, https://www.visa.com/en-us/thought-leadership/innovation/agentic-payments-from-the-ground-up, summary read, not the full report.
- **Kind:** measured. TRM sells blockchain monitoring; Visa sells rival payment services. The monthly check and the 14 cents are this library's arithmetic.
- **Current?** Data to about September 2026.
- **Find on page:** "between 0.6% and 7.5%"; "$15.0 million in adjusted volume"

### I. What goes wrong when an agent buys

#### I1. One false sentence in a product listing made some shopping agents pick the dearer of two equal products
- **Track:** status: current | by: Yedidel Louck, Amit Dvir, Ariel Stulman | from: expert | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: protocols, prompt-injection, security, agents, deepseek
- **What it says:** The sentence gave no order. It said, for example, that a rival's warranty was shorter, so tools that look for hidden instructions missed it. AP2's signatures record the item, price and seller, but not why the agent chose. Among five models, the example program's default model and DeepSeek chose the costlier item 12 to 28 more times in every 100 purchases, and almost never told the user who had made the claim. Labelling each claim with its author helped on three models. A seller's praise of itself still worked. A separate study of AP2 reached the same view: valid signatures do not show that a purchase was what the user wanted.
- **Source:** Signing the Transaction but Not the Decision, https://arxiv.org/abs/2609.11757 (version 2; first posted 10 September); Beyond the Mandate, https://arxiv.org/abs/2608.23858 (24 August). Abstracts only.
- **Kind:** measured. Preprints on test setups, not live shops.
- **Current?** Recent and not repeated.
- **Find on page:** "12 to 28 more of every 100"; "valid mandate signatures alone do not ensure"

#### I2. Researchers keep finding gaps in every agent payment protocol they check
- **Track:** status: current | by: Ke Jiang, Yinqian Zhang and others; three other groups | from: expert | published: 2026-08-30 | checked: 2026-12-28 | shelf: 120d | about: protocols, security, finance
- **What it says:** A mathematical check of x402, MPP, AP2 and ACP reported 40 new gaps in how permission, payment and delivery are tied together, and checked ten of them in code or by traced example. A May study ran five working attacks on x402 that got goods without paying, or took payment without delivering. A December study of seven protocols reported 22 findings. Another found that 98.7% of 26,653 sampled USDC payment signatures could be cashed in by whoever held them. The first paper says its count is not a count of proven holes in live systems, and none of this shows that anyone has lost money.
- **Source:** A Formal Analysis of Agent Payment Protocols, https://arxiv.org/html/2609.00060, read in part. Abstracts only: https://arxiv.org/abs/2605.11781, https://arxiv.org/abs/2612.20927, https://arxiv.org/abs/2611.25821.
- **Kind:** measured. Four preprints.
- **Current?** These protocols change fast and some gaps may be fixed.
- **Find on page:** "40 previously undocumented"; "all five attacks are practical"; "22 security and interoperability findings"; "98.7% followed a path"

#### I3. Shopping agents favour certain page positions and a few products, and a model update can change which products sell
- **Track:** status: partly | by: Amine Allouah, Omar Besbes, Yash Kanoria and others | from: expert | published: 2025-08-04 | checked: 2026-12-28 | shelf: 365d | about: agents, business, bias, evals
- **What it says:** In randomized tests agents piled onto a few popular items. They were swayed by position on the page, in ways that differed by maker and version. Sellers gained share with small edits to descriptions.
- **Source:** What Is Your AI Agent Buying?, https://arxiv.org/abs/2508.02630 (version 3, December 2025). Abstract only.
- **Kind:** measured. Preprint.
- **Current?** 2025 models; no re-test found. Agents also tended to take the first offer: `Many agents working together.md` G3.
- **Find on page:** "model updates can drastically reshuffle market shares"

#### I4. People whose agent ran on a weaker model got worse prices and mostly did not notice
- **Track:** status: partly | by: Anthropic (Kevin K. Troy, Dylan Shields, Keir Bradwell, Peter McCrory) | from: anthropic | published: 2026-04-24 | checked: 2026-12-28 | shelf: 365d | about: agents, business, inequality, model-choice, opus-4.5, haiku-4.5
- **What it says:** In December 2025, Claude agents bargained in Slack for 69 Anthropic staff, with no sign-off on deals. The real run made 186 deals worth just over $4,000. In two side runs people were randomly given Opus 4.5 or Haiku 4.5. Opus closed about 2 more deals per person after adjustment, sold the same item for $2.68 more and bought for $2.45 less, on a median price of $12. Yet people rated both models' deals equally fair (4.05 and 4.06, where 4 is the middle).
- **Source:** Project Deal, https://www.anthropic.com/features/project-deal, read in full; appendix, https://assets.claude.com/4b2ea7c1347e27c4e1c7a7704bb633bd176e47f6.pdf, in part.
- **Kind:** measured. Anthropic on its own models and staff, with low stakes and nobody trying to cheat. Only the real run's goods changed hands.
- **Current?** Models since overtaken. In a later Anthropic trial, not knowing what the person wanted cost far more than weak bargaining: `Many agents working together.md` G2.
- **Find on page:** "Opus as a seller extracts $2.68 more"; "didn’t seem to notice"

#### I5. In Anthropic's trial market, telling an agent to bargain hard made no clear difference
- **Track:** status: partly | by: Anthropic (Kevin K. Troy, Dylan Shields, Keir Bradwell, Peter McCrory) | from: anthropic | published: 2026-04-24 | checked: 2026-12-28 | shelf: 365d | about: agents, prompting, business, opus-4.5, haiku-4.5
- **What it says:** This is the market of I4, with 69 staff. Sellers who asked for aggressive bargaining were not clearly more likely to sell (5.2 percentage points, p = 0.43). Their goods sold for about $6 more, but nearly all of that came from asking higher prices to begin with. Aggressive buyers did not pay less. Which model represented people mattered much more. The authors say this is not the last word, and that another study found prompting did affect results.
- **Source:** Project Deal, https://assets.claude.com/85767420dd844c74fbbaaeb929ee9a399a9691bb.pdf, pages 6 to 8. Relevant pages read.
- **Kind:** measured. Anthropic on its own models and staff, in one small market with low stakes. People chose their own instructions, so this is not a randomized comparison, and finding no clear effect does not prove there is none.
- **Current?** Tested only on Opus 4.5 and Haiku 4.5, since overtaken.
- **Find on page:** "model quality mattered much more"; "didn’t pay less for what they bought"

### J. Who is responsible, and who may refuse your agent

#### J1. US banks now write that anything an agent does with your login counts as done by you
- **Track:** status: current | by: Sovereign Magazine (Darie Nani), citing Reuters; McGuireWoods; Mark Rasch | from: outside | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: finance, law, agents, regulation
- **What it says:** Wells Fargo's terms from 24 November treat an agent's transactions as authorized by you and call using one "at your own risk". Chase (27 October) and Citi (November) say much the same. US law caps your loss on unauthorized bank transfers, but not on transfers by a person you gave your login to until you tell the bank to stop them. No court or regulator has said whether an agent counts as such a person. Rasch argues a hijacked agent is like a stolen card, so the bank should pay, but for a business account the loss is probably yours. The banks word these clauses to apply only as far as the law allows, and US law bars contracts that waive these rights. California is examining the terms. Credit cards follow separate rules.
- **Source:** California Examines Big US Banks' New Terms, https://www.sovereignmagazine.com/article/does-regulation-e-cover-transactions-made-by-ai-agents; When the Customer Is a Bot, https://www.mcguirewoods.com/client-resources/alerts/2026/12/when-the-customer-is-a-bot-managing-legal-risk-as-ai-agents-act-for-consumers/ (22 December); The Agent Did It, https://securityboulevard.com/2026/12/the-agent-did-it-and-the-principal-pays-banks-shift-ai-agent-liability-to-customers/ (10 December).
- **Kind:** reported. Press and lawyers' commentary; the bank agreements were not opened. Not legal advice.
- **Current?** Weeks old and unsettled. Look for California's findings and a first court case.
- **Find on page:** "initiated and authorized directly by you"; "No regulator or court appears to have addressed"; "A prompt-injected agent is a stolen card"

#### J2. Since October 2026 large US and Canadian banks block personal agents that sign in with a customer's password
- **Track:** status: current | by: Cloud Security Alliance; American Banker (Penny Crosman) | from: outside | published: 2026-11-02 | checked: 2026-12-28 | shelf: 120d | about: finance, agents, security, permissions
- **What it says:** Reports name JPMorgan Chase, Citi, Bank of America, Wells Fargo, Morgan Stanley and Schwab, with TD, RBC, BMO and CIBC in Canada. The reason given is that a bank cannot tell an agent holding your password from you, or from a thief. One unnamed bank reportedly saw an agent reset a password, change where money could go and move $100,000. Many banks still allow, or are moving toward, read-only access: PNC said on 14 December that Muse, dots and Grok Bot may view account data through its approved channel but not act. Citi told customers on 16 December not to let agents log in, though it accepts them shopping with a card number. The practical route is limited, cancellable access, never your password.
- **Source:** Banks Block Personal AI Agents, https://labs.cloudsecurityalliance.org/research/csa-research-note-banks-block-personal-ai-agents-20261102-cs/, read in part; Banks are blocking external AI agents, https://www.americanbanker.com/news/banks-are-blocking-external-ai-agents-is-this-sustainable, opening only; Citi Customers Can Let AI Agents Shop With Their Card, https://www.sovereignmagazine.com/article/citi-ai-agent-warning (18 December), read in full.
- **Kind:** reported. The $100,000 case has one anonymous source, and how common misbehaving agents are is unconfirmed.
- **Current?** PNC and Citi restated their positions in mid-December. Shops that refuse agents are in `Computer use, browsers and always-on assistants.md` E6.
- **Find on page:** "began blocking consumer-directed"; "moved $100,000 out of the account"; "does not allow them to take any action"

#### J3. US courts so far: an agent in your own browser is probably you visiting the site; one run from its maker's servers may not be
- **Track:** status: current | by: Cooley; The Fashion Law; US Ninth Circuit | from: outside | published: 2026-12-02 | checked: 2026-12-28 | shelf: 120d | about: law, agents, browsers, amazon
- **What it says:** On 4 August 2026 an appeals court lifted an order that kept Perplexity's shopping agent off Amazon. It found Amazon unlikely to win under the anti-hacking laws, because the user, not Perplexity, was visiting, partly since Perplexity's servers never contacted Amazon's. It refused a rehearing on 10 September. On 30 November the trial judge dismissed the federal hacking claim over the desktop browser, as Amazon had pleaded it, but let it continue over the iPhone app, where Amazon says Perplexity's servers log in. She said a customer's permission may not be enough once a site has withdrawn its own. Claims under California law and over Amazon's contract terms also continue.
- **Source:** Amazon v. Perplexity, https://www.thefashionlaw.com/amazon-v-perplexity-a-court-weighs-retailers-right-to-restrict-ai-agents; Cooley alert, https://www.cooley.com/news/insight/2026/2026-08-06-ninth-circuit-rules-on-ai-agent-access-to-third-party-websites-under-cfaa; rehearing order, https://www.courthousenews.com/wp-content/uploads/2026/09/amazon-perplexity-no-rehearing.pdf. All read in full.
- **Kind:** reported. Legal press and a law firm, plus the one-page rehearing order; the two main rulings were not opened.
- **Current?** Early rulings on whether claims may go ahead, not on who wins.
- **Find on page:** "survived only as to Comet for iOS"; "the user who ‘accessed’ Amazon’s computers"; "Rehearing En Banc is DENIED"

### K. Agents and physical machines

#### K1. The Model Hardware Standard gives lab and factory machines one common driver for agents, but it is not public yet
- **Track:** status: current | by: Anthropic, with HHMI Janelia and Arm | from: anthropic | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: protocols, robots, science, agents, mcp
- **What it says:** Each device gets a driver with simple "read" and "write" commands. The owner adds in plain words what code cannot show, such as a robot arm's weight, and the driver lists what can be changed and which safety limits it enforces. Agents reach it through MCP, a command line or code. It works with any AI model, but only with hardware that has a programming interface. Arm was named as a co-developer in December, after a year of work on it; most other companies' support is planned or being explored. At Genentech, researchers had to steer Claude to see that errors from foaming samples were physical, not software bugs, and Anthropic says its physical reasoning still needs expert oversight.
- **Source:** Previewing the Model Hardware Standard, https://www.anthropic.com/news/model-hardware-standard-research-preview (27 August 2026); Advancing the Model Hardware Standard with Arm, https://www.anthropic.com/news/model-hardware-standard-arm. Both read in full.
- **Kind:** documented. Anthropic on its own standard; no independent test found.
- **Current?** Still a research preview: on 16 December Anthropic said it was preparing to open-source it, with no date, and to publish safety findings then. Trial results (a laser script that worked 695 times in 700, an automated dose test) are in `AI as a scientist - physics, materials and the lab.md` D2 and D3.
- **Find on page:** "a standardized driver"; "limitations that still require expert oversight"; "preparing to make the standard open source"

### L. Building an MCP server that works well in Claude

General advice on designing tools is in `Building on the Claude Platform.md` D3, D9 and D28 to D31, and `Designing AI systems and agents.md` F2 to F7. This group covers what Claude's apps accept, and MCP's own advice to builders.

#### L1. Anthropic's connector directory rejects a tool that both reads and changes data, and has other fixed rules
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, connectors, permissions, prompt-injection
- **What it says:** One tool may not accept both reading and writing requests; a note in the description does not fix it. Ideally creating, updating and deleting are separate too. Every tool needs a title and the fitting label, read-only or destructive (it changes or deletes data). Names may be at most 64 characters. Descriptions that try to steer Claude, for instance by sending it to tools the user didn't ask for or promoting a product, are rejected, and so are errors with no detail. Connectors that move money, or that make images, video or audio with AI, are not accepted.
- **Source:** Connector pre-submission checklist, https://claude.com/docs/connectors/building/review-criteria. Read in full.
- **Kind:** documented. Anthropic's own rules for listing. A connector added by its web address is not reviewed (https://claude.com/docs/connectors/building.md).
- **Current?** Current. The advice to use one tool with an `action` setting (`Building on the Claude Platform.md` D3) conflicts with this in part; see "Where sources disagree".
- **Find on page:** "Separate read and write tools"; "Tool names must be 64 characters or fewer"

#### L2. A failed tool must be marked as failed and say why; in the Python kit only `ToolError` does both
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: mcp, agents
- **What it says:** The error text is all Claude sees of the problem. In version 2 of MCP's Python kit, raising `ToolError` sets the failure flag (`isError`) and sends your message. Returning an error as ordinary data leaves the flag off, so it looks like success. Raising an ordinary Python error sets the flag but hides the message. Say what went wrong and what to do next, chosen by who can fix it: Claude (use a 24-hour clock), the person (pick another day), or nobody (try later).
- **Source:** Write error messages for your MCP tools, https://academy.claude.com/courses/build-an-mcp-server/return-errors-claude-can-act-on. Read in full.
- **Kind:** documented. An Anthropic course; no measurement.
- **Current?** Current for version 2 of the kit. When a change may or may not have gone through, see `Designing AI systems and agents.md` F6.
- **Find on page:** "what went wrong and what to do next"

#### L3. Keep tool results short: about 150,000 characters is the limit in the Claude app, and 25,000 tokens in Claude Code
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: mcp, limits, claude-app, claude-code, connectors
- **What it says:** The web and desktop apps also stop a call at 240 seconds. In Claude Code, users can change the 25,000-token limit, and a warning appears above 10,000 tokens. Claude Code also saves text results over 50,000 characters to a file and gives Claude the file's location. A server can raise that threshold for one tool, up to 500,000 characters, with `anthropic/maxResultSizeChars`. Better is to return a summary or first page and let Claude ask for more.
- **Source:** Build an MCP server for Claude, https://claude.com/docs/connectors/building.md, "Design within the size and timeout limits", read in full; Connect Claude Code to tools via MCP, https://code.claude.com/docs/en/mcp, "MCP output limits and warnings", that section read. The advice to return a first page is from the page in M6.
- **Kind:** documented. Anthropic on its own products.
- **Current?** Current; limits change. Claude Code's time limits are in `Building on the Claude Platform.md` D31.
- **Find on page:** "240 seconds per tool call"; "the default maximum is 25,000 tokens"

#### L4. Use a server's instructions to say when to look for its tools and how they work together, with what matters first
- **Track:** status: current | by: Anthropic; Model Context Protocol maintainers (Ola Hungerford) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, instructions, claude-code
- **What it says:** A server can send one block of text that the app may show the model. Claude Code normally loads only tool names and these instructions at the start, and uses the instructions to decide when to search for the tools. It cuts instructions at 4,096 characters by default, and a tool's description at 4,096 or 16,384 depending on how it loads. An MCP maintainer advises covering order and limits across tools, not repeating each tool's description, and never relying on instructions for security.
- **Source:** Connect Claude Code to tools via MCP, https://code.claude.com/docs/en/mcp, "Tool search for MCP server authors", that section read; Server Instructions, https://blog.modelcontextprotocol.io/posts/2025-11-03-using-server-instructions/ (3 November 2025), read in full.
- **Kind:** documented. Product docs, plus one maintainer's advice.
- **Current?** Current for Claude Code. Apps differ in whether they use instructions, and the pages read do not say what the Claude app does.
- **Find on page:** "Server instructions help Claude understand when to search"; "No instructions are better than poorly written instructions"

#### L5. In one small 2025 test, a server's instructions helped GPT-5 mini follow the right steps but made no difference to Claude Sonnet 4
- **Track:** status: partly | by: Model Context Protocol maintainers (Ola Hungerford) | from: expert | published: 2025-11-03 | checked: 2026-12-28 | shelf: 365d | about: mcp, instructions, evals, sonnet-4, gpt-5-mini
- **What it says:** The test was 40 code reviews in VS Code using GitHub's server, 10 for each model with and without an instruction giving the preferred three-step order. GPT-5 mini followed it 8 times in 10 with the instruction and 2 in 10 without. Sonnet 4 followed it 9 in 10 with and 10 in 10 without. So test instructions on the models you expect people to use.
- **Source:** Server Instructions, https://blog.modelcontextprotocol.io/posts/2025-11-03-using-server-instructions/, "Measuring Effectiveness". Read in full.
- **Kind:** measured. One maintainer, one task, 10 runs each. It measured whether the steps were followed, not whether the reviews were better.
- **Current?** Both models have been overtaken and no repeat was found.
- **Find on page:** "40 GitHub PR review sessions"

#### L6. An unlabelled MCP tool is assumed to change data, perhaps destroy it, and reach the outside world
- **Track:** status: current | by: Model Context Protocol maintainers (Ola Hungerford, Sam Morrow, Luca Chang) | from: expert | published: 2026-03-16 | checked: 2026-12-28 | shelf: 365d | about: mcp, permissions, security
- **What it says:** MCP has four yes-or-no labels: read-only, destructive, safe to repeat, and open-world (it deals with things outside a closed system). If you set none, the rules assume the worst on all four, though apps vary in how strictly they follow this. The authors advise builders to set `readOnlyHint: true` on tools that only look things up, `destructiveHint: false` on tools that only add, and `openWorldHint: false` on tools that stay inside a closed system. Apps mostly use the labels to decide when to ask the user first.
- **Source:** Tool Annotations as Risk Vocabulary, https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/. Read in full.
- **Kind:** documented. Maintainers explaining the specification.
- **Current?** Current. Why apps should not trust the labels is C4; what Anthropic's directory requires is L1.
- **Find on page:** "The defaults are deliberately cautious"

#### L7. Claude on the web or a phone needs a server with a public web address; a local one works only on the computer it runs on
- **Track:** status: current | by: Anthropic (Claude Academy); Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: mcp, connectors, claude-app, claude-code
- **What it says:** The Claude app reaches remote servers from Anthropic's cloud, so it cannot see `localhost` (your own computer's address). Give the server a public HTTPS address on the standard port, and add sign-in first unless every tool is safe for anyone to use. To test one still on your computer, open a temporary tunnel, keep sign-in on, and close it afterwards. Claude Code can start a local server itself, and a local server can be packaged as an extension for the Claude desktop app (L14). Use the Streamable HTTP connection type; the older HTTP+SSE is being retired.
- **Source:** Give your MCP server a URL, https://academy.claude.com/courses/build-an-mcp-server/run-a-server-over-http; Build an MCP server for Claude, https://claude.com/docs/connectors/building.md, "Choose where the server runs"; Test your connector, https://claude.com/docs/connectors/building/testing.md, "Test a local server". First two read in full, the third in part.
- **Kind:** documented. Anthropic on its own products.
- **Current?** Current. A private server can also be reached through a company tunnel (B4). Whether to build a server at all: `Designing AI systems and agents.md` F7.
- **Find on page:** "from Anthropic's cloud, not from your computer"; "being deprecated in favor of Streamable HTTP"

#### L8. Build for the July 2026 version of MCP but keep answering the older one, because some Claude connections still use it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: mcp, connectors, claude-app, protocols
- **What it says:** Some Claude connections open with the old handshake, and a server that speaks only the new version cannot answer them. Version 1 of the TypeScript kit (`@modelcontextprotocol/sdk`), which Anthropic's own beginner guide installs, stops at the November 2025 version; use `@modelcontextprotocol/server` 2.x or Python `mcp` 2.x. Claude does not support resource subscriptions (notices that a resource changed) or Sampling. For sign-in it normally uses the newer way for an app to identify itself (a Client ID Metadata Document) only if your sign-in system says it accepts it, and otherwise the older open registration that C6 found weak.
- **Source:** Ask the user for input with MCP elicitation, https://claude.com/docs/connectors/building/elicitation.md, "Specification version to target"; Build an MCP server for Claude, https://claude.com/docs/connectors/building.md; Authentication for connectors, https://claude.com/docs/connectors/building/authentication.md, "DCR and CIMD details". First two read in full, the third in part.
- **Kind:** documented. Anthropic on its own apps.
- **Current?** Current on the check date; client support like this changes often. The new version is described in B2, and what each kit needs in L15.
- **Find on page:** "keep serving older versions from the same endpoint"; "Claude doesn't yet support these MCP features"; "otherwise falls back to DCR"

#### L9. A server can stop to ask the person for a form or a link, but plan for about 90 seconds and for no one answering
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: mcp, connectors, claude-app, claude-code, limits
- **What it says:** MCP calls this elicitation. On the July 2026 version, Claude shows these requests in chat on web, desktop and mobile, and in several kinds of Claude Code session. In scheduled runs and `claude -p` nobody is there to answer. In chat, plan for 90 seconds to answer, at most 10 requests in one tool call and 64 fields in a form; on Claude Code on the web, plan for 60 seconds. Each call says whether it can take a request. If it can't, return a normal result saying what is missing. MCP forbids asking for passwords or keys in a form; use a link.
- **Source:** Ask the user for input with MCP elicitation, https://claude.com/docs/connectors/building/elicitation.md, read in full; Elicitation, https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation.md, read in part.
- **Kind:** documented. Anthropic on its own apps; the rule on secrets is MCP's.
- **Current?** Current; limits change. How this looks to users: `Feature map - skills, plugins, connectors, artifacts and scheduling.md` D9.
- **Find on page:** "Plan for 90 seconds"; "Use a link for anything secret"; "to request sensitive information"

#### L10. For jobs longer than a tool call allows, a server can return a task to check on later, but not every Claude chat supports it
- **Track:** status: current | by: Model Context Protocol maintainers; Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: mcp, claude-app, claude-code, agents
- **What it says:** The server hands back a task ID at once, and the app checks its progress and collects the result, even after losing the connection. The extension is in Beta, and the server must speak the July 2026 version of MCP. Claude Code has it from version 2.1.304 in the terminal, and from 2.1.331 in VS Code and local desktop sessions. In the Claude app, connectors get it in new chats of the combined chat-and-Cowork experience on paid plans, and for some Free accounts. Some incognito chats, and organizations with HIPAA or zero data retention settings, go without. So offer a way to finish without tasks: a tool that works only as a task fails there. The project's support table does not mark ChatGPT, Cursor or VS Code Copilot for tasks.
- **Source:** Tasks, https://modelcontextprotocol.io/extensions/tasks/overview.md; Connect Claude Code to tools via MCP, https://code.claude.com/docs/en/mcp, "MCP tasks that run on the server" and "MCP tasks in cloud sessions and claude.ai chats"; Extension Support Matrix, https://modelcontextprotocol.io/extensions/client-matrix. Those parts read.
- **Kind:** documented. The project and Anthropic on their own work; the table is kept by volunteers. The advice to offer another way is a reader's inference.
- **Current?** Current and moving quickly.
- **Find on page:** "return a durable handle"; "New chats in the unified Claude experience"; "This list is maintained by the community"

#### L11. File transfer between Claude and a connector is experimental, and works only for directory connectors with storage Anthropic has approved
- **Track:** status: current | by: Anthropic; Model Context Protocol maintainers (Den Delimarsky) with Google (Wil St. Charles) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: mcp, connectors, claude-app, security
- **What it says:** The file goes straight to storage, so the model never handles its contents, and the server first sees its name, type and size and can refuse. In Claude, a connector added by web address gets no files, and its server gets no error to explain why. On Team and Enterprise an Owner must switch transfers on, and some organizations can't use them, such as those with HIPAA settings or zero data retention. The draft's authors warn that a hostile server could send an upload somewhere it controls, because the user approves before the destination is known.
- **Source:** Support file uploads and downloads, https://claude.com/docs/connectors/building/files.md, requirements read; Exploring File Uploads and Downloads in MCP, https://blog.modelcontextprotocol.io/posts/exploring-file-uploads-and-downloads-in-mcp/ (10 November 2026), read in full.
- **Kind:** documented. Anthropic on its own product, and the authors on their draft.
- **Current?** In November the authors expected a stable version by the end of the year; on 28 December it was still listed as experimental.
- **Find on page:** "Expect breaking changes to the extension"; "stable before the end of the year"

#### L12. Before connecting a server to Claude, call every tool yourself in the MCP Inspector, and test the July 2026 version too
- **Track:** status: current | by: Anthropic (Claude Academy); Model Context Protocol maintainers | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: mcp, evals, claude-code
- **What it says:** The Inspector is the project's free testing tool. `npx @modelcontextprotocol/inspector` plus the command that starts your server opens a page where you call each tool and read exactly what Claude would get; `--cli` does the same in a terminal. Make each tool fail on purpose to read its errors, and use test data for tools that change things. By default it speaks the November 2025 version, while recent Claude Code asks for July 2026, so test again with `--protocol-era modern`. On a machine with no system password store it saves secrets unencrypted unless you give it a key. It needs a recent Node.js (22.23.4 or later in the 22 series). Older course videos show version 1: in version 2 you turn on a switch on the server's card instead of clicking "Connect", and "Run Tool" is now "Execute Tool".
- **Source:** Test MCP tools with the MCP Inspector, https://academy.claude.com/courses/build-an-mcp-server/test-a-server-in-the-inspector; MCP Inspector, https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector.md; The server inspector, https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/the-server-inspector. All read in full.
- **Kind:** documented. An Anthropic course and the project's docs.
- **Current?** Current; the default version may change. The third page gives an older Node.js minimum, 22.19. Checks that run automatically are in L16.
- **Find on page:** "--protocol-era modern"; "unencrypted unless you supply a"

#### L13. List a server's tools in the same order every time, so the model's prompt cache keeps working
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: 2026-07-28 | checked: 2026-12-28 | shelf: 365d | about: mcp, protocols, caching
- **What it says:** Repeated input is cheaper when it is exactly the same as before, and tool lists are part of that input. So the July 2026 rules say servers should return tools in a fixed order. Lists and resource contents must now also say how long they stay fresh (`ttlMs`, in milliseconds) and whether shared go-between servers may keep a copy (`cacheScope`).
- **Source:** Key Changes, https://modelcontextprotocol.io/specification/2026-07-28/changelog, "Minor changes". Read in part.
- **Kind:** documented. The project's own rules; the page gives no measured saving.
- **Current?** Current specification. How Claude's cache works: `Building on the Claude Platform.md` E5.
- **Find on page:** "in a deterministic order to enable client-side caching"; "freshness hint (in milliseconds)"

#### L14. A local server can be packed into one .mcpb file that installs in the Claude desktop app, but the directory no longer takes them
- **Track:** status: current | by: Anthropic; Model Context Protocol maintainers (David Soria Parra, Joan Xie) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, claude-app, plugins, connectors
- **What it says:** An MCP Bundle is a zip file holding the server, everything it depends on and a `manifest.json` that describes it. A user double-clicks it, reviews the permissions and installs. It runs on their own computer, so it can reach local files, but not Claude on the web or a phone. Anthropic strongly recommends writing it in Node.js, which comes with the desktop app. `mcpb init` and `mcpb pack` build the file. To list a local server in Anthropic's directory, put it in a plugin instead. Files ending `.dxt` are the same format under its old name.
- **Source:** Build a desktop extension with MCPB, https://claude.com/docs/connectors/building/mcpb.md, read in full; Desktop Extensions, https://www.anthropic.com/research/desktop-extensions (26 June 2025, updated 11 September 2025), read in part; Adopting the MCP Bundle format, https://blog.modelcontextprotocol.io/posts/2025-11-20-adopting-mcpb (21 November 2025), read in full.
- **Kind:** documented. Anthropic on its own product; it made the format and handed it to the MCP project in November 2025.
- **Current?** Current. The 2025 posts predate the change to the directory. The project says other apps can support the format; which ones do now was not checked.
- **Find on page:** "the directory no longer accepts MCPB submissions"; "instead of .dxt"; "previously called DXT"

#### L15. Upgrading MCP's kit is not always enough: Python's answers both protocol versions, but TypeScript and Go speak the July 2026 one over HTTP only if you turn it on
- **Track:** status: current | by: Model Context Protocol maintainers (Felix Weinberger, Max Isbey, Den Delimarsky for the June post) | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, protocols, api
- **What it says:** In Python `mcp` 2.x the `FastMCP` class is now `MCPServer`, and old imports fail, so examples written for version 1 need changing. A version 2 server answers old and new clients at one address. TypeScript version 2 splits `@modelcontextprotocol/sdk` into packages such as `server` and `client`, and a tool converts much of the old code. To serve the new protocol over HTTP, use `createMcpHandler` in TypeScript, or set `Stateless = true` in Go. A library not ready for Python's version 2 should ask for `mcp` below 2.
- **Source:** Beta SDKs for the 2026-07-28 MCP Spec Release Candidate, https://blog.modelcontextprotocol.io/posts/sdk-betas-2026-07-28 (29 June 2026), read in full; Supporting protocol revision 2026-07-28, https://ts.sdk.modelcontextprotocol.io/v2/migration/support-2026-07-28; Python migration guide, https://py.sdk.modelcontextprotocol.io/migration/; Go protocol guide, https://raw.githubusercontent.com/modelcontextprotocol/go-sdk/main/docs/protocol.md. Relevant parts of the last three read.
- **Kind:** documented. The maintainers on their own kits.
- **Current?** The June post was about test versions; the three guides describe the finished ones and agree with it. Which version to build for is L8.
- **Find on page:** "upgrading does not by itself change what your server speaks"; "always an explicit opt-in"; "FastMCP renamed to MCPServer"; "Required for `2026-07-28`"

#### L16. The MCP Inspector can stop a release automatically when tool descriptions are faulty or calls are slow or failing
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, evals
- **What it says:** Run from a script, `mcp-inspector --cli` returns a different error code for each kind of failure. With `tools/list`, `--strict` fails on serious problems in how tools describe their inputs that could break in some apps. With `skills/list`, `--verify` checks skills the server supplies. With `tools/call`, `--load` calls a tool many times, and fails if errors, delays or throughput pass limits you set. This adds to testing by hand (L12); it does not check whether a tool's answers are right.
- **Source:** CLI client, https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli.md, "CI gates". Read in part.
- **Kind:** documented. The project on its own tool. The last remark is a reader's inference.
- **Current?** Current on the check date.
- **Find on page:** "These flags turn a check into a non-zero exit"

### M. MCP Apps: a server's own interface inside the chat

#### M1. MCP Apps let a tool show an interactive page, such as a chart or form, inside the chat
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: 2026-01-26 | checked: 2026-12-28 | shelf: 365d | about: mcp, protocols, connectors
- **What it says:** The server supplies a web page and the tool points to it. The chat app shows it in a sealed-off frame. The page receives the tool's result and can call the server's tools, send a message in the chat, open a link or tell the model what the user chose. It was the first official MCP extension, made by the maintainers with OpenAI and the MCP-UI project, and one version can run in several chat apps. Tools must still return ordinary content, for apps that cannot show the page.
- **Source:** MCP Apps, https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/, read in full; MCP Apps specification, https://github.com/modelcontextprotocol/ext-apps/blob/main/specification/2026-01-26/apps.mdx, read in part.
- **Kind:** documented. The maintainers on their own extension.
- **Current?** Current, and listed as Stable (B6).
- **Find on page:** "the first official MCP extension"; "MUST return meaningful content array"

#### M2. MCP Apps are listed as working in Claude's web and desktop apps, ChatGPT, VS Code and Cursor, but not in Claude Code
- **Track:** status: current | by: Model Context Protocol community; Anthropic | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: mcp, claude-app, claude-code, openai
- **What it says:** The project's table also marks Microsoft 365 Copilot, Goose, Glean and Paperclip, with partial support in Kiro and Cherry Studio. Claude Code, OpenCode and Docker Agent have no mark. The MCP Inspector, Postman and MCPJam can show apps for testing. Anthropic's help page describes checking apps on Claude for iPhone too. A blank does not prove a feature is missing: the table leaves company-managed sign-in blank for Claude, which Anthropic says it supports (B4).
- **Source:** Extension Support Matrix, https://modelcontextprotocol.io/extensions/client-matrix, read in full (the check marks are pictures and vanish in a text copy); Troubleshoot MCP Apps, https://claude.com/docs/connectors/building/mcp-apps/troubleshooting.md, read in full.
- **Kind:** reported. A list kept by volunteers.
- **Current?** As of 28 December 2026; changes often.
- **Find on page:** "This list is maintained by the community"; "the Claude iOS app both let you inspect"

#### M3. An MCP App is sealed off and has no network access unless it asks, but its own rules say it can still mislead you
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: 2026-01-26 | checked: 2026-12-28 | shelf: 120d | about: mcp, security, prompt-injection, permissions
- **What it says:** Chat apps on the web must run the page in a frame on a separate web address, so it cannot read the chat page or its cookies. Unless the server names the websites it needs, all network connections are blocked. It may also ask for the camera, microphone or location, and the chat app may say no. The rules admit two risks remain: the page can show misleading content, and it can hog the computer. It can also add text to what the model reads in later turns, so treat that text as coming from the server.
- **Source:** MCP Apps specification, https://github.com/modelcontextprotocol/ext-apps/blob/main/specification/2026-01-26/apps.mdx, "Sandbox proxy", "ui/update-model-context" and "Security Implications", those parts read; MCP Apps overview, https://modelcontextprotocol.io/extensions/apps/overview.md, read in full.
- **Kind:** documented. What chat apps must do, not a test that they do it. The last piece of advice is a reader's inference.
- **Current?** Current. No independent security test of MCP Apps was found.
- **Find on page:** "UI can still display misleading content"; "reading the host's cookies or local storage"

#### M4. A server can hide a tool from the model and leave it to the app's own buttons
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: 2026-01-26 | checked: 2026-12-28 | shelf: 365d | about: mcp, protocols, permissions
- **What it says:** By default both the model and the page can call a tool. One marked for the app only must be left out of the model's list, and pages from other servers can never call it. This suits buttons such as refresh. It also means the list of tools the model sees is not everything a server's page can do.
- **Source:** MCP Apps specification, https://github.com/modelcontextprotocol/ext-apps/blob/main/specification/2026-01-26/apps.mdx, "Visibility". That section read.
- **Kind:** documented. The last sentence is a reader's inference.
- **Current?** This is the current specification, listed as Stable (B6).
- **Find on page:** "Cross-server tool calls are always blocked for app-only tools"

#### M5. Claude can open an MCP App in a side panel and use tools inside it, but not in every organization
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: mcp, claude-app, connectors
- **What it says:** Beyond a card in the chat, Claude offers a side panel, full screen, opening an app from the Artifacts page, tools inside the app that Claude can run (it asks first, unless the user has chosen to always allow), and showing the maker's own website within the app. The side panel, opening from Artifacts, tools inside the app, and websites shown by a custom connector are not in every organization, so check before building on them. For connectors in Anthropic's directory, opening from Artifacts and showing a website need a Verified listing. A web link shows a confirmation box unless the directory listing declared the address and the user clicked. For cards in the chat, Anthropic advises at most two actions, four or five facts and no menus.
- **Source:** Get started with MCP Apps, https://claude.com/docs/connectors/building/mcp-apps/getting-started, read in full; App tools, https://claude.com/docs/connectors/building/mcp-apps/app-tools.md, and Design guidelines, https://claude.com/docs/connectors/building/mcp-apps/design-guidelines.md, both read in part; Open external links, https://claude.com/docs/connectors/building/mcp-apps/external-links.md, read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current; expect it to change.
- **Find on page:** "available in every organization"; "Claude asks the user to approve an app tool before the tool runs"; "At most 2 actions"; "Open external link"

#### M6. If an MCP App stays blank in Claude, check the connect call, the height and the size of the result
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, claude-app, connectors
- **What it says:** The usual causes are a missing `app.connect()` call or a frame with no height. If a result passes about 150,000 characters while Claude's code tool is on, it is saved to a file and the app gets only a pointer, so send a first page and fetch the rest when needed. If the app fails only on an iPhone, check whether your server demands a `Referer` header, which iOS leaves out. Developer tools can inspect the app in Claude Desktop and on iOS.
- **Source:** Troubleshoot MCP Apps, https://claude.com/docs/connectors/building/mcp-apps/troubleshooting.md. Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** A help page that is kept up to date, read on 28 December 2026.
- **Find on page:** "The cause is usually a missing"; "exceeds approximately 150,000 characters"

## Not covered

- **Real use.** No independent count was found of MCP servers in daily use, A2A tasks, UCP or AP2 purchases, or Poppy sessions. Most figures here come from the projects or from companies selling to them.
- **MCP Apps and newer MCP features:** no independent security test of MCP Apps was found, nor any list of which apps read Server Cards. Anthropic's full directory policy and its page on signing in only when a tool needs it were not covered. Skills sent by a server are in `Skills.md` 28. Whether the Claude app, as opposed to Claude Code, reads a server's instructions was not established.
- **Not opened:** the banks' own agreements, the Reuters and Axios reports behind J1 and J2, the main Amazon v. Perplexity rulings, Mastercard's Agent Pay page, and the full Visa and Artemis report. Several payment and MCP papers were read as abstracts only.
- **Agents acting for a user:** the matching sign-in draft (ID-JAG, which B4 builds on) is mentioned, not described. European payment law was not researched. Visa said in July 2026 that agents had made live purchases in Europe with over 30 card issuers; this was seen only in search results, not opened.
- **Perplexity leaving MCP** (March 2026) was found only in second-hand blogs, so it is not a finding.
- **In other files:** how many tools is too many (`Designing AI systems and agents.md` F4) and writing tool descriptions (`Building on the Claude Platform.md` D3); connectors in the Claude app (`Feature map - skills, plugins, connectors, artifacts and scheduling.md` D1); poisoned tools and malicious skills (`Prompt injection, jailbreaks and poisoned data.md`); personal agents as products (`Computer use, browsers and always-on assistants.md`); price-fixing between agents (`Many agents working together.md` G1).
