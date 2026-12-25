# Search Content Writer

A Claude skill that writes, rewrites and audits web pages for any brand. It aims for pages that read like a knowledgeable person wrote them, survive a fact check, and can be found in Google and cited in AI answers.

It is module 13 of the [Growth Operating System](../../README.md) and also works alone.

- [How it works](#how-it-works)
- [Install](#install)
- [Quick start](#quick-start)
- [Brand profile](#the-brand-profile)
- [Draft checker](#the-draft-checker)
- [Worked example](#worked-example)
- [Method and evidence](METHODOLOGY.md)
- [Limits](#limits)

## What it does

| You ask for | You get |
| --- | --- |
| "Write a page on X" | A researched draft, its sources, a list of gaps, and review dates |
| "Humanize this page" | An edit that keeps every fact and protects passages that already rank |
| "Check my page" and a URL | A verdict, the search data behind it, fixes in priority order, and replacement copy |

It will tell you when a page isn't worth writing, when a claim has no source, and when it couldn't check something. It won't promise rankings, citations or a pass from an AI detector.

## How it works

### Architecture

The core file stays short and loads detail only when a step needs it. Everything specific to a brand lives in a separate private profile, so the same skill works for any company.

```mermaid
flowchart TB
  REQ["Request<br/>topic, draft or URL"]
  BP["Brand profile<br/>private, one per brand"]
  DATA["Connected data<br/>Search Console, keywords,<br/>analytics, web search"]
  subgraph SK[" "]
    CORE["<b>search-content-writer</b><br/>SKILL.md: priority order,<br/>3 modes, 7 steps"]
    REF["references/<br/>research, writing,<br/>search rules, delivery"]
    CHK["scripts/check_draft.py<br/>pattern check, runs locally"]
    EV["references/evidence.md<br/>why each rule exists"]
    CORE -->|"loads when needed"| REF
    CORE -->|"runs on the draft"| CHK
    REF -.->|"backed by"| EV
  end
  REQ --> CORE
  BP --> CORE
  DATA --> CORE
  CHK --> PAGE["Page, rewrite or audit"]
  REF --> PAGE
  PAGE --> HAND["Handover<br/>gaps, reviewer,<br/>review dates"]
```

### Process

There are 2 gates. A page that adds nothing stops early, and a page with open gaps is delivered as a draft.

```mermaid
flowchart TD
  A(["Request"]) --> M{"Which mode?"}
  M -->|"Audit"| AU["Read the full page<br/>and its search data"]
  AU --> AR(["Verdict, evidence,<br/>prioritised fixes"])
  M -->|"Write or rewrite"| B["1. Load the brand profile"]
  B --> C["2. Research the question,<br/>rivals and AI answers"]
  C --> G1{"Does the page<br/>add something?"}
  G1 -->|"No"| S1(["Stop and tell the user"])
  G1 -->|"Yes"| D["3. Set the goal,<br/>ask for proof"]
  D --> E["4. Draft"]
  E --> F["5. Check every fact"]
  F --> H["6. Edit and run the checker"]
  H --> G2{"Any open gaps?"}
  G2 -->|"Yes"| S2(["Deliver as a draft,<br/>gaps listed"])
  G2 -->|"No"| I["7. Deliver with sign-off list"]
  I --> R["Human review and publish"]
  R --> K["Review at day 7, 28 and 90"]
  K -->|"Results feed the next rewrite"| C
```

### How each claim is handled

```mermaid
flowchart TD
  A["A checkable claim"] --> P{"Is it about<br/>the brand's product?"}
  P -->|"Yes"| L{"Listed as live in<br/>the brand profile?"}
  L -->|"No"| X["Leave it out,<br/>tell the user"]
  L -->|"Yes"| KEEP["Keep it"]
  P -->|"No"| S{"Confirmed by the user or<br/>a source you opened?"}
  S -->|"Yes"| N{"Does the source say<br/>exactly this?"}
  N -->|"Yes"| KEEP2["Keep it, with<br/>source and year"]
  N -->|"Narrower"| RW["Rewrite to match<br/>the source"]
  S -->|"Not found"| V["Mark it verify<br/>and list it"]
  S -->|"Contradicted or invented"| DEL["Delete it"]
```

PNG versions of all 3 diagrams are in [`diagrams/`](diagrams).

## Install

**Claude Code, whole suite**

```bash
/plugin marketplace add avikbal-dm/claude-seo-skills
/plugin install growth-os@avikbal-growth-os
```

**Claude Code, this skill only**

```bash
git clone https://github.com/avikbal-dm/claude-seo-skills.git
mkdir -p ~/.claude/skills
cp -r claude-seo-skills/plugins/growth-os/skills/search-content-writer ~/.claude/skills/
```

**Claude apps**

Download [`bundles/search-content-writer.skill`](../../bundles/search-content-writer.skill) and upload it where you manage your skills. Whether you can add one depends on your plan and your organization's settings.

## Quick start

1. Copy [`brand-profile-template.md`](../../plugins/growth-os/skills/search-content-writer/assets/brand-profile-template.md) to a private place, name it `brand-profile.md` and fill in what you know.
2. Connect Search Console, a keyword tool and analytics if you have them. Without them the skill uses web search and says what it couldn't check.
3. Ask:

```text
Using my brand profile, write a page that answers "what does a goods lift
inspection cost" for warehouse managers in the UK. Ask me for what you need first.
```

```text
Check this page and tell me what to fix first: https://example.com/page
```

```text
This page ranks for the queries below. Rewrite it without losing them: [paste]
```

## The brand profile

The profile holds what the skill must never guess: who you sell to, which features are live, which claims are off limits, what proof you have, who may be named as an author, and how you write.

**Keep it out of public repositories.** A good profile contains roadmap items and audiences you don't want to attract. This repo's `.gitignore` excludes `brand-profile.md` for that reason. The skill is told to treat the file as confidential, but you should still read every page before publishing.

A [completed example](../../plugins/growth-os/skills/search-content-writer/assets/brand-profile-example.md) for a fictional company shows the level of detail that helps.

## The draft checker

```bash
python scripts/check_draft.py draft.md --keyword "goods lift inspection cost"
```

It reads Markdown, HTML or plain text, needs Python 3.8 or later, has no dependencies and sends nothing anywhere.

| It flags | It can't judge |
| --- | --- |
| Placeholders left in | Whether a fact is true |
| Unnamed studies and experts | Whether the page is useful |
| Figures with no link nearby | Whether a source supports the claim |
| Clusters of stock phrases | Tone |
| "Not X, it's Y" sentences | Whether a contrast is a fair correction |
| Even or clipped rhythm | Whether it will rank |
| Near-identical answers | |
| H1 and opening that miss the main phrase | |

`--json` gives machine-readable output. `--strict` exits with an error if anything is marked `FIX`, which is useful in a publishing pipeline. The word lists are in English.

## Worked example

Harrowgate Lifts is a fictional company. [Before](example-before.md) and [after](example-after.md) are both in this folder.

**Before**

> In today's fast-paced warehouse environment, a robust and seamless inspection process is crucial. It's not just about compliance, it's about peace of mind. Our innovative remote monitoring helps you unlock effortless uptime.

The checker's result:

```text
example-before.md (markdown): words 69, sentences 6

[FIX] unnamed authority: Name the study or the person, or cut the claim.
    - Studies show

[LOOK] match: H1: H1 does not contain every word of "goods lift inspection cost". Fine if it still plainly matches the question.
    - Why goods lift inspections matter

[LOOK] match: opening: The first 120 words do not contain every word of "goods lift inspection cost".

[LOOK] stock phrases: 7 in one paragraph: unlock, seamless, effortless, crucial, robust, innovative, in today's
    - In today's fast-paced warehouse environment, a robust and seamless inspection process i...

[LOOK] reframes: 1 possible 'not X, it's Y' construction(s). Keep only real corrections.
    - It's not just about compliance, it's

[LOOK] figures without a link: 1 sentence(s) with a figure and no link in the same paragraph.
    - Studies show that 40% of lift failures are preventable.

6 flag(s). This checks patterns only. Facts, usefulness and tone need a person.
```

One problem needs the brand profile to catch: remote monitoring is only a pilot, so the page shouldn't promise it.

**After**

> A goods lift inspection is priced on 3 things: how many lifts you have, how many floors each one serves, and whether we can work while the warehouse is running. A visit usually costs [need: real price range].

```text
example-after.md (markdown): words 185, sentences 10

[FIX] open gaps: 2 placeholder(s) left. Not ready to publish.
    - [need: real price range]
    - [need: real duration]

1 flag(s). This checks patterns only. Facts, usefulness and tone need a person.
```

Both remaining gaps are real. The company hasn't supplied its price range or the time a visit takes, so the skill asks for them and leaves the page as a draft.

## Limits

- Results depend on the inputs. With no real example, number or opinion from you, the page will be accurate and ordinary.
- Writing is one part of ranking. Authority, crawling, indexing and reputation also decide the outcome.
- The research behind the search rules is mostly observational, and AI engines change often. The dated sections need checking every 6 months.
- The skill has been tested on its worked example and its checker has unit tests. It has not been measured against other tools or in a controlled ranking test.
- It is not legal, medical or financial advice. Have a qualified person review regulated content.

## Files

```text
plugins/growth-os/skills/search-content-writer/
├── SKILL.md                      workflow, modes and priority order
├── references/
│   ├── research.md               question, rivals, AI answers, baseline
│   ├── writing.md                voice, structure, words to watch
│   ├── search-rules.md           SEO, AEO and GEO rules by strength of evidence
│   ├── delivery.md               page elements, schema, sign-off, review dates
│   └── evidence.md               sources and their limits
├── assets/
│   ├── brand-profile-template.md
│   └── brand-profile-example.md
└── scripts/
    └── check_draft.py
```

## Contributing

Issues and pull requests are welcome. For a rule change, include the source, what it measured and its limits. For a new flag in the checker, add one test it should catch and one it should leave alone, then run:

```bash
python -m unittest discover tests
```

Please don't include client names, private data or real brand profiles.

## Author and license

Avik Bal, B2B digital marketing practitioner and author of *CITED: The Growth Operating System for AI Search*. [LinkedIn](https://www.linkedin.com/in/avikbal/) · [GitHub](https://github.com/avikbal-dm)

Released under the [MIT License](../../LICENSE).
