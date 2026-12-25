---
name: search-content-writer
description: >
  Write, rewrite or audit a web page so it reads like a knowledgeable person
  wrote it, holds up to a fact check, and can be found in Google and cited in AI
  answers. Works for any brand from a short brand profile. Use when someone asks
  to write a blog post, article, guide, landing page or service page, to rank for
  a keyword, to humanize or improve a page, to check or audit web content, or to
  make a page work for SEO, GEO, AEO or AI Overviews, even if they only paste a
  URL and say "check my page". Covers research, page goal, drafting, fact
  checking, voice, internal links, schema and measurement. For planning what to
  publish across a whole site, use content-engine.
license: MIT
metadata:
  author: Avik Bal
  version: "1.0.0"
---

# Search Content Writer

Produce one page that answers a real question better than what already ranks, using facts the brand can defend.

Most weak pages fail for one of 3 reasons: they say nothing new, they claim things nobody checked, or they bury the answer. The workflow below is ordered to catch those problems before any sentence is polished.

## What wins when rules collide

1. Accurate
2. Clear
3. Specific
4. Sounds like the brand or the named author
5. Matches what the reader searched for
6. Follows the style rules

Drop a search or style rule whenever it makes the page less true or harder to read.

## Pick the mode

| The user wants | Mode | Start at |
| --- | --- | --- |
| A new page | Write | Step 1 |
| An existing page improved or humanized | Rewrite | Step 1, then "Rewriting a live page" |
| An opinion on a page | Audit | "Auditing a page" |

## Step 1. Load the brand profile

Look for a brand profile in the project or the conversation (`brand-profile.md` or similar). It holds the facts this skill must not guess: audience, live product claims, banned claims, proof, authorship, language and design rules.

If there is none, ask for the few items this page depends on, using `assets/brand-profile-template.md` as the checklist. A full profile is worth creating for repeat work, but don't hold up a single page for it. `assets/brand-profile-example.md` shows a completed one for a fictional company.

Treat the profile as confidential. Never quote internal notes such as roadmap items or excluded audiences in public copy.

## Step 2. Research

Read `references/research.md` and settle:

- the main question, the search intent and the reader
- what already ranks, what AI answers say, and who they cite
- what this page will add that those pages lack
- for an existing page, the queries it already earns

Use connected data first (Search Console, a keyword tool, analytics), then web search. If a source is missing, say what could not be checked. Never estimate a volume, ranking or citation and present it as data.

Stop and tell the user if the page would add nothing, if the topic doesn't serve their audience, or if another page on their site already covers it.

## Step 3. Set the goal and ask for proof

State the one action the page supports and how it will be measured. An early-stage guide and a pricing page need different calls to action.

Then ask, in one short message, for the 2 or 3 inputs that would help most:

- a real case or example, including what went wrong
- the brand's own numbers
- a specialist's opinion and the reason for it
- a mistake they see often

Search the brand's own published pages for these too, since usable cases are often there already. If an input is still missing, leave `[need: detail]` in the draft and list it at the end. A page with open gaps is a draft.

## Step 4. Draft

Read `references/writing.md` and `references/search-rules.md`.

Let the material decide the shape. Answer the main question in the first paragraph, go deeper, and stop when the reader's questions are answered. Give each answer one home: a definition repeated in a summary box, a takeaway list and an FAQ makes the page longer without making it better.

## Step 5. Check every fact

List each checkable claim and give it one of 4 outcomes:

| The claim | Do this |
| --- | --- |
| Confirmed by the user or a source you opened | Keep it, with the source and year |
| Source says something narrower | Rewrite it to match the source |
| Might be true, no source found | Mark `[verify]` and list it |
| Contradicted, or invented to fill a gap | Delete it |

Search snippets and memory are leads, not sources. Open the page. Check titles, meta descriptions, alt text and schema as well as the body.

Product claims have an extra test: the brand profile must list the feature as live. Regulated topics keep every condition and exception, even when the sentence gets longer.

## Step 6. Edit

Run the mechanical check on the draft:

```bash
python scripts/check_draft.py draft.md --keyword "main phrase"
```

It flags patterns to look at. It can't judge quality, and a clean result doesn't mean the page is good. Fix in this order: substance, structure, sentences, words.

Then read the page once as the target reader and answer 3 questions. What does this say that a generic answer wouldn't? Could the brand defend each claim? Where did attention drift?

## Step 7. Deliver

Read `references/delivery.md` for page elements, links, schema, images and the sign-off list. Deliver only what the user can use: a page someone will paste into a CMS needs different output from a draft going to an editor.

End with a short handover:

- open gaps and claims to confirm
- who should review it, by role
- what to check at day 7, 28 and 90

Never say the page will rank, be cited or pass as human-written. Report a check as done only if you ran it.

## Rewriting a live page

A page that already earns traffic has something to lose.

1. Get its queries, clicks and positions before editing. Save them as the baseline.
2. Keep the URL, title, H1 and the passages that match those queries unless there is a reason to change them. Tell the user before changing any.
3. Keep every number, name, date, quote, link and legal condition. Flag what looks wrong instead of quietly fixing it.
4. Improve what surrounds those passages. Leave good sentences alone.
5. If the user asks you to edit the live site, make targeted replacements, preview them, confirm the approval covers publishing, then verify the public page while logged out.

## Auditing a page

Read the full rendered page, not a summary, then collect its search data. Report in this order:

1. The verdict in 1 or 2 sentences.
2. The search data that supports it.
3. What works, so nobody breaks it.
4. Fixes in priority order, each with the evidence and the change to make.
5. Replacement copy for the most important fixes.
6. What you could not check.

Separate what the data shows from your explanation of it. Falling clicks are a fact; the cause is usually a hypothesis.

## Working with the rest of the suite

`search-demand-map` and `content-engine` decide what to write. This skill writes it. Hand over to `structured-data-engine` for complex markup, `authority-engine` when the page needs links to compete, `conversion-cro` when it gets traffic without leads, and `growth-intelligence` for reporting. It also works alone.

## Reference files

| File | Read it when |
| --- | --- |
| `references/research.md` | Planning or auditing a page |
| `references/writing.md` | Drafting or editing prose |
| `references/search-rules.md` | Shaping a page for search and AI answers |
| `references/delivery.md` | Preparing the final output |
| `references/evidence.md` | A user asks why a rule exists, or the rules are over 6 months old |
