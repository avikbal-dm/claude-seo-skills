# Methodology

This page explains why the skill works the way it does. Sources, with their limits, are in [`references/evidence.md`](../../plugins/growth-os/skills/search-content-writer/references/evidence.md).

## The idea

Search and AI answers have made general information cheap. A reader can get the basic answer without visiting a page, so a page needs something the answer box lacks: a real number, a case, a judgement, or a rule that others have out of date.

That sets the order of work. Decide whether the page has anything to add, collect the proof, write, check the facts, and only then edit the style. A polished draft with nothing to say is still a draft with nothing to say.

## 5 design decisions

### 1. Accuracy outranks everything

The priority order is accurate, clear, specific, on voice, matched to the search, then style. A keyword that makes a sentence misleading goes. A legal condition that makes a sentence longer stays.

### 2. The brand is a separate file

Many content prompts mix method and brand facts, which makes them hard to share and easy to leak. Here the method is public and the brand profile is private. It also gives product claims a simple test: if the profile doesn't list a feature as live, the page can't mention it.

### 3. Missing information stays visible

When a model lacks a fact, the easy failure is a plausible invention. The skill gives it an alternative: a marked gap and a question to the user. A page with gaps is always labelled a draft.

### 4. No quotas

Fixed counts such as 12 FAQs, 10 headings or 2,000 words push a writer to repeat answers. Current research gives little support for FAQ blocks or layout as citation factors, and repeated answers make a page tiring to read. Each answer gets one home.

### 5. Style rules look for clusters

One flagged word means nothing, and "leverage" is the right word on a finance page. The rules ask for a rewrite when several patterns meet in one paragraph. They also warn about overcorrection, since prose stripped down to short, careful sentences reads as machine-made too.

## How strong is the evidence?

| Rule | Strength | Basis |
| --- | --- | --- |
| Match title, H1 and opening to the question | Strong | Held up in 2 large observational studies and is consistent with Google and Microsoft guidance |
| Add an original point of view | Strong as guidance | Google's own guide. Hard to measure directly |
| Fact check before publishing | Strong as guidance | Google's guidance, and plain professional duty |
| Include price, specifications and recent dates | Moderate | One controlled test with generated pages |
| Write answers that stand alone | Moderate | Microsoft guidance and how retrieval works |
| Avoid contrast framing and stock phrases | Moderate | Corpus comparison by a marketing firm |
| Fix structure before vocabulary | Moderate | A large study of fiction, applied here by judgement |
| Protect ranking passages in a rewrite | Moderate | One benchmark, and practice |
| FAQ blocks, schema or llms.txt for AI citations | Weak or none | No within-site effect found, or not used by Google Search |

"Strong" means the best support available, in a field where most studies are observational and the engines keep changing.

## Measuring a page

Save a baseline before editing. Then check at 3 points:

- **Day 7:** is it indexed and working? Rankings mean little yet.
- **Day 28:** are non-brand impressions and clicks moving?
- **Day 90:** are qualified leads and AI citations moving?

Use the same question set for AI citations each time and run it more than once, because answers vary between runs.

One page's before and after can't prove cause. Seasons, algorithm updates and competitors all move the same numbers. Treat the result as evidence for the next decision.

## Keeping it current

Two parts go out of date: the word list in `writing.md` and the rules in `search-rules.md`. Both carry a date. If they are more than 6 months old, check the primary sources again before relying on them, and record what changed in the release notes.
