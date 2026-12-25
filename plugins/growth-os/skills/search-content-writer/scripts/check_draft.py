#!/usr/bin/env python3
"""Flag patterns worth a second look in a web draft (Markdown, HTML or text).

Usage:
    python check_draft.py draft.md [--keyword "main phrase"] [--json] [--strict]

The output is a list of prompts for an editor. It is not a quality score and it
is not an AI detector. Standard library only; nothing leaves your machine.
"""
import argparse
import html
import json
import re
import statistics
import sys
from pathlib import Path

TELLS = """this matters|what matters most|worth noting|rather than simply|not simply
|is more than a|quietly|steady|dependable|thoughtful|meaningful|multifaceted|genuinely
|remarkably|looking ahead|what comes next|adds another layer|delve|delves|tapestry|realm
|testament|unleash|unlock|unlocks|supercharge|game-changer|cutting-edge|groundbreaking
|revolutionize|revolutionise|transformative|seamless|seamlessly|effortless|effortlessly
|unparalleled|future-proof|elevate|empower|empowers|harness|pivotal|crucial|vibrant
|intricate|leverage|robust|holistic|streamline|innovative|in today's|let's dive in
|it is important to note|furthermore|moreover|additionally|in conclusion|serves as
|plays a role in|paving the way""".replace("\n", "").split("|")

REFRAMES = [
    r"\b(?:it|this|that)(?:'s| is) not (?:just |only |simply |about )?[^.?!]{2,70}[.,;:] ?(?:it|this|that)(?:'s| is)\b",
    r"\b(?:it|this|that) isn't (?:just |only |about )?[^.?!]{2,70}[.,;:] ?(?:it|this|that)(?:'s| is)\b",
    r"\bnot only\b[^.?!]{2,80}\bbut\b",
    r"\bmost (?:people|teams|companies|businesses) (?:think|believe|assume)\b",
    r"\bthe real (?:issue|problem|question|answer) is\b",
    r"\bmore than just\b",
]
ABBREV = re.compile(r"\b(?:e\.g|i\.e|etc|vs|Dr|Mr|Mrs|Ms|Prof|Inc|Ltd|No|Art|Sec|approx)\.$")


def load(path):
    """Return (kind, blocks). A block is (type, text, has_link)."""
    raw = Path(path).read_text(encoding="utf-8", errors="replace").replace("\u2019", "'")
    is_html = bool(re.search(r"<(?:p|h1|h2|div|article|body)[\s>]", raw, re.I))
    blocks = []
    if is_html:
        raw = re.sub(r"(?is)<(script|style|svg|nav|footer)\b.*?</\1>", " ", raw)
        for m in re.finditer(r"(?is)<(h[1-6]|p|li|td|th|figcaption)\b[^>]*>(.*?)</\1>", raw):
            text = html.unescape(re.sub(r"<[^>]+>", " ", m[2]))
            text = re.sub(r"\s+", " ", text).strip()
            tag = m[1].lower()
            kind = tag if tag[0] == "h" and tag != "th" else {"p": "p", "li": "li"}.get(tag, "cell")
            if text:
                blocks.append((kind, text, "<a " in m[2].lower()))
        return "html", blocks
    raw = re.sub(r"(?s)\A---\n.*?\n---\n", "", raw)
    raw = re.sub(r"(?s)```.*?```", "", raw)
    para = []

    def flush():
        if para:
            joined = " ".join(para)
            blocks.append(("p", clean(joined), has_link(joined)))
            para.clear()

    def has_link(s):
        return bool(re.search(r"\]\(|https?://", s))

    def clean(s):
        s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
        s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
        return re.sub(r"\s+", " ", re.sub(r"[*_`]{1,3}", "", s)).strip()

    for line in raw.splitlines():
        s = line.strip()
        head = re.match(r"(#{1,6})\s+(.*)", s)
        item = re.match(r"(?:[-*+]|\d+[.)])\s+(.*)", s)
        if head:
            flush()
            blocks.append((f"h{len(head[1])}", clean(head[2]), False))
        elif item:
            flush()
            blocks.append(("li", clean(item[1]), has_link(s)))
        elif s.startswith("|"):
            flush()
            if not re.fullmatch(r"[|\s:-]+", s):
                blocks.append(("cell", clean(s.strip("|").replace("|", " ")), has_link(s)))
        elif not s:
            flush()
        else:
            para.append(s.lstrip("> "))
    flush()
    return "markdown", [b for b in blocks if b[1]]


def sentences(text):
    out, buf = [], ""
    for part in re.split(r"(?<=[.!?])\s+", text):
        buf = f"{buf} {part}".strip()
        if not ABBREV.search(buf):
            out.append(buf)
            buf = ""
    return out + ([buf] if buf else [])


def short(text, n=90):
    return text if len(text) <= n else text[: n - 3].rstrip() + "..."


def words(text):
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text.lower())


def check(blocks, keyword=None):
    flags = []

    def add(level, name, detail, items=()):
        flags.append({"level": level, "check": name, "detail": detail, "examples": [short(i) for i in list(items)[:5]]})

    everything = " ".join(t for _, t, _ in blocks)
    paras = [(t, link) for k, t, link in blocks if k == "p"]
    body = [(t, link) for k, t, link in blocks if k in ("p", "li")]

    gaps = re.findall(r"\[(?:need|verify|TK|source)[^\]]*\]|\bTKTK\b|\bTK\b|lorem ipsum", everything, re.I)
    if gaps:
        add("fix", "open gaps", f"{len(gaps)} placeholder(s) left. Not ready to publish.", gaps)

    h1 = [t for k, t, _ in blocks if k == "h1"]
    if len(h1) != 1:
        add("look", "H1", f"Found {len(h1)} H1 headings. A page normally has 1.", h1)
    levels = [int(k[1]) for k, _, _ in blocks if re.fullmatch(r"h[1-6]", k)]
    if any(b - a > 1 for a, b in zip(levels, levels[1:])):
        add("look", "heading levels", "A heading level is skipped.")

    if keyword:
        key = set(words(keyword))
        opening = set(words(everything)[:120])
        if h1 and not key <= set(words(h1[0])):
            add("look", "match: H1", f'H1 does not contain every word of "{keyword}". Fine if it still plainly matches the question.', h1)
        if not key <= opening:
            add("look", "match: opening", f'The first 120 words do not contain every word of "{keyword}".')

    for text, _ in body:
        low = text.lower()
        found = [w for w in TELLS if re.search(rf"(?<![\w-]){re.escape(w)}(?![\w-])", low)]
        if len(found) >= 3:
            add("look", "stock phrases", f"{len(found)} in one paragraph: {', '.join(found[:8])}", [text])

    hits = [m[0] for p in REFRAMES for t, _ in body for m in re.finditer(p, t, re.I)]
    if hits:
        add("look", "reframes", f"{len(hits)} possible 'not X, it's Y' construction(s). Keep only real corrections.", hits)

    dashes = everything.count("\u2014")
    if dashes:
        add("look", "em dashes", f"{dashes} found. A style choice; follow the brand profile.")

    figure = re.compile(r"(?:[$\u20ac\u00a3]\s?\d|\d\s?(?:%|per ?cent|million|billion|times)\b|\d%)")
    bare = [s for t, link in body if not link for s in sentences(t) if figure.search(s)]
    if bare:
        add("look", "figures without a link", f"{len(bare)} sentence(s) with a figure and no link in the same paragraph.", bare)
    vague = re.findall(r"\b(?:studies show|experts (?:say|agree)|research (?:shows|suggests)|it is widely known)\b", everything, re.I)
    if vague:
        add("fix", "unnamed authority", "Name the study or the person, or cut the claim.", vague)

    sents = [s for t, _ in paras for s in sentences(t)]
    lengths = [len(words(s)) for s in sents if words(s)]
    stats = {"words": len(words(everything)), "sentences": len(lengths)}
    if len(lengths) >= 12:
        mean, spread = statistics.mean(lengths), statistics.pstdev(lengths)
        stats.update(mean_sentence=round(mean, 1), spread=round(spread, 1))
        if spread / mean < 0.35:
            add("look", "even rhythm", f"Sentences average {mean:.0f} words and vary little.")
        if sum(n <= 10 for n in lengths) / len(lengths) > 0.6:
            add("look", "clipped prose", "Over 60% of sentences have 10 words or fewer.")

    seen, repeats = [], []
    for s in (s for t, _ in body for s in sentences(t)):
        w = set(words(s))
        if len(w) < 8:
            continue
        for old_w, old_s in seen:
            if len(w & old_w) / len(w | old_w) >= 0.6:
                repeats.append(f"{short(old_s, 40)} / {short(s, 40)}")
                break
        seen.append((w, s))
    if repeats:
        add("look", "repeated answers", f"{len(repeats)} sentence pair(s) say nearly the same thing.", repeats)
    return stats, flags


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft")
    ap.add_argument("--keyword", help="main phrase the page should match")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--strict", action="store_true", help="exit 1 if anything is marked 'fix'")
    args = ap.parse_args()
    if not Path(args.draft).is_file():
        sys.exit(f"File not found: {args.draft}")
    kind, blocks = load(args.draft)
    if not blocks:
        sys.exit("No readable text found.")
    stats, flags = check(blocks, args.keyword)
    if args.json:
        print(json.dumps({"format": kind, "stats": stats, "flags": flags}, indent=2, ensure_ascii=False))
    else:
        print(f"{args.draft} ({kind}): " + ", ".join(f"{k} {v}" for k, v in stats.items()))
        for f in sorted(flags, key=lambda f: f["level"]):
            print(f"\n[{f['level'].upper()}] {f['check']}: {f['detail']}")
            for e in f["examples"]:
                print(f"    - {e}")
        print("\nNo flags." if not flags else f"\n{len(flags)} flag(s).", "This checks patterns only. Facts, usefulness and tone need a person.")
    if args.strict and any(f["level"] == "fix" for f in flags):
        sys.exit(1)


if __name__ == "__main__":
    main()
