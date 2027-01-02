#!/usr/bin/env python3
"""Check a claim ledger before it becomes a pre-call brief.

    python scripts/check_ledger.py ledger.json --truth truth-sheet.md --answers answers/

The ledger lists what AI tools say about the seller and what is wrong with it.
This script makes sure of three things a seller cannot afford to get wrong:

1. Every quote is word for word in the saved answer it is credited to.
2. Every correction rests on a fact in the truth sheet that has a source.
3. "3 of 8 answers say this" is counted, not estimated.

It cannot tell whether a verdict is right. That is a judgment, and a person
should read it. Exit code: 0 sound, 1 has problems, 2 cannot run.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_sources import clean, in_order, squash  # noqa: E402

VERDICTS = {"wrong": "Wrong", "outdated": "Out of date", "true": "True, and it hurts us", "right": "Right, so do not repeat it",
            "unproven": "We cannot prove otherwise", "missing": "Not mentioned"}
DAMAGE = {"rules us out": 0, "weakens us": 1, "minor": 2}


def read_truth(path):
    """Facts from a Markdown table: | T1 | fact | source | date checked |"""
    facts = {}
    for line in Path(path).read_text(encoding="utf-8-sig").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and re.fullmatch(r"T\d+", cells[0]):
            if cells[0] in facts:
                raise ValueError(f"truth sheet lists {cells[0]} twice")
            source = "" if cells[2].lower() in ("", "-", "none", "tbc", "unknown") else cells[2]
            facts[cells[0]] = {"fact": cells[1], "source": source, "checked": cells[3] if len(cells) > 3 else ""}
    if not facts:
        raise ValueError("no facts found in the truth sheet; rows start with T1, T2 and so on")
    return facts


def read_answers(folder):
    answers = {p.name: squash(clean(p.read_text(encoding="utf-8-sig"))) for p in sorted(Path(folder).glob("*")) if p.suffix in (".md", ".txt")}
    if not answers:
        raise ValueError(f"{folder}: no saved answers. Without them this is a guess, not a brief; use the hypothesis format instead")
    return answers


def check(claims, facts, answers):
    problems, rows = [], []
    for n, c in enumerate(claims, 1):
        bad = lambda text: problems.append(f"claim {n} ({c.get('claim', 'untitled')}): {text}")
        verdict, quotes = c.get("verdict"), c.get("quotes", [])
        if verdict not in VERDICTS:
            bad(f"verdict must be one of {', '.join(VERDICTS)}")
            continue
        if c.get("damage") not in DAMAGE:
            bad(f"damage must be one of {', '.join(DAMAGE)}")
        good = set()
        for q in quotes:
            name, text = q.get("file", ""), q.get("quote", "")
            parts = [squash(p) for p in re.split(r"\[?\.\.\.\]?", clean(text)) if p.strip()]
            if name not in answers:
                bad(f"no saved answer called {name!r}")
            elif len(text.split()) < 3:
                bad(f"quote {text!r} is too short to prove anything")
            elif not in_order(parts, answers[name]):
                bad(f"these words are not in {name}: {text!r}")
            else:
                good.add(name)
        if verdict != "missing" and not good:
            bad("no quote that checks out")
        if verdict == "missing" and quotes:
            bad("a missing claim cannot have a quote")
        truth = facts.get(c.get("truth", ""))
        if verdict in ("wrong", "outdated", "missing"):
            if not truth:
                bad("a correction needs a fact from the truth sheet, such as T2")
            elif not truth["source"]:
                bad(f"{c['truth']} has no source, so the seller cannot prove it. Find one, or mark the claim unproven")
        rows.append(c | {"count": len(good), "files": sorted(good), "fact": truth})
    return problems, rows


def markdown(rows, answers):
    rank = lambda c: (DAMAGE.get(c.get("damage"), 3), -c["count"])
    out = [f"# Claim ledger: {len(answers)} saved answers", "", "Checked: quotes are word for word, and each correction has a sourced fact.",
           "This is what AI tools said when asked, not proof of what this buyer read.", ""]
    for verdict, title in VERDICTS.items():
        group = sorted((c for c in rows if c["verdict"] == verdict), key=rank)
        if not group:
            continue
        out += [f"## {title}", ""]
        for c in group:
            seen = "in none of the answers" if verdict == "missing" else f"in {c['count']} of {len(answers)} answers"
            out.append(f"- **{c['claim']}** ({seen}; {c.get('damage')})")
            out += [f"  - {q['file']}: \"{q['quote']}\"" for q in c.get("quotes", [])]
            if c["fact"]:
                out.append(f"  - {c['truth']}: {c['fact']['fact']} Source: {c['fact']['source'] or 'none'}")
        out.append("")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ledger")
    ap.add_argument("--truth", required=True)
    ap.add_argument("--answers", required=True, help="folder with one file per saved answer")
    args = ap.parse_args(argv)
    try:
        claims = json.loads(Path(args.ledger).read_text(encoding="utf-8-sig"))
        facts, answers = read_truth(args.truth), read_answers(args.answers)
        problems, rows = check(claims, facts, answers)
    except (OSError, ValueError, AttributeError, TypeError) as error:
        print(f"Cannot check this: {error}", file=sys.stderr)
        return 2
    if problems:
        print("Fix these before writing the brief:")
        print("\n".join(f"- {p}" for p in problems))
        return 1
    print(markdown(rows, answers), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
