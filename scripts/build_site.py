#!/usr/bin/env python3
"""Rebuild site/ from the example checkers. Run from the repo root.

    python scripts/build_site.py

The page shows that stdout. It does not rewrite examples/brief.md.
"""
import html
import json
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
RUNS = SITE / "runs"
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))
import check_ledger as cl  # noqa: E402

CORRECTION = ("wrong", "outdated", "missing")
QUOTE_LINE = re.compile(r'^\s+- (\S+\.md): "(.*)"\s*$')
BRIEF_COUNT = re.compile(r'"([^"]+)"\s*\((\d+) of (\d+)')


def run(args):
    result = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True)
    return result.returncode, result.stdout.decode("utf-8"), result.stderr.decode("utf-8")


def save_run(path, command, code, stdout, stderr, extra_lines=()):
    header = [f"date: {date.today().isoformat()}", f"command: {command}", f"exit: {code}", *extra_lines, ""]
    blob = "\n".join(header) + "\n--- stdout ---\n" + stdout + "--- stderr ---\n" + stderr
    path.write_bytes(blob.encode("utf-8"))
    return blob


def stdout_of(blob):
    start = blob.index("--- stdout ---\n") + len("--- stdout ---\n")
    end = blob.index("--- stderr ---\n", start)
    return blob[start:end]


def parse_claims(stdout):
    claims, section, current = [], "", None
    for line in stdout.splitlines():
        if line.startswith("## "):
            section, current = line, None
        elif line.startswith("- **"):
            current = {"section": section, "summary": line, "details": [], "files": []}
            claims.append(current)
        elif current is not None and line.startswith("  - "):
            current["details"].append(line)
            match = QUOTE_LINE.match(line)
            if match and match.group(1) not in current["files"]:
                current["files"].append(match.group(1))
    return claims


def checker_quotes(stdout):
    return [match.group(2) for line in stdout.splitlines() if (match := QUOTE_LINE.match(line))]


def compare_brief(brief, quotes):
    """Counted quotes in examples/brief.md against checker quote lines."""
    rows, disagrees = [], False
    for quote, count, total in BRIEF_COUNT.findall(brief):
        containing = sum(quote in line for line in quotes)
        equal = sum(quote == line for line in quotes)
        count_ok = containing == int(count)
        equal_ok = equal > 0
        if not count_ok or not equal_ok:
            disagrees = True
        rows.append(
            f"brief quote paired with {count} of {total}; "
            f"checker quote lines containing it: {containing}; "
            f"checker quote lines equal to it: {equal}; "
            f"count_matches: {'yes' if count_ok else 'no'}; "
            f"equal_to_a_checker_quote: {'yes' if equal_ok else 'no'}\n"
            f"brief quote: {quote}"
        )
    return disagrees, rows


def refusal_ledger(claims, facts):
    changed = []
    out = json.loads(json.dumps(claims))
    for claim in out:
        fact = facts.get(claim.get("truth", ""))
        if claim.get("verdict") not in CORRECTION and fact is not None and not fact["source"]:
            changed.append((claim["claim"], claim["verdict"], "wrong", claim["truth"]))
            claim["verdict"] = "wrong"
    return out, changed


def render_page(ctx):
    out = []
    out.append("""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pre-call buyer brief — worked example</title>
<style>
:root { color-scheme: light; }
* { box-sizing: border-box; }
body { margin: 0; background: #e6e0d4; color: #1c1915;
  font-family: Georgia, "Iowan Old Style", "Palatino Linotype", Palatino, serif; }
a { color: #1e3f72; }
a:focus-visible, button:focus-visible, summary:focus-visible, select:focus-visible {
  outline: 2px solid #1e3f72; outline-offset: 2px; }
.sheet { max-width: 46rem; margin: 0 auto; background: #fbf7f0; min-height: 100vh;
  padding: 1.5rem 1.25rem 3.5rem; box-shadow: 0 0 0 1px #d4cdc0; }
.what { margin: 0; font-size: 1.05rem; line-height: 1.4; }
.links { font-family: "Segoe UI", sans-serif; font-size: 0.92rem; line-height: 1.5; }
.links a { display: block; overflow-wrap: anywhere; }
.sample { display: inline-block; margin: 0.2rem 0 0.6rem; padding: 0.12rem 0.4rem;
  background: #1c1915; color: #fbf7f0; font-family: "Segoe UI", sans-serif;
  font-size: 0.72rem; letter-spacing: 0.06em; text-transform: uppercase; }
h2 { font-size: 1.15rem; margin: 1.6rem 0 0.4rem; }
.note { font-family: "Segoe UI", sans-serif; font-size: 0.95rem; }
pre { font-family: Consolas, "Courier New", monospace; font-size: 0.82rem; line-height: 1.45;
  background: #fff; border: 1px solid #d4cdc0; padding: 0.75rem; overflow: auto;
  white-space: pre-wrap; margin: 0.4rem 0 0.8rem; }
.filelink { font-family: "Segoe UI", sans-serif; font-size: 0.88rem; }
.ledger-heading { margin: 1rem 0 0; font-family: Consolas, monospace; font-size: 0.95rem; }
details.claim { border-top: 1px solid #d4cdc0; padding: 0.35rem 0; }
summary { cursor: pointer; font-weight: 600; }
.source { margin: 0.7rem 0 0.2rem; }
.source p { margin: 0 0 0.25rem; font-family: "Segoe UI", sans-serif; font-size: 0.88rem; }
.refusal { border-left: 4px solid #8c2f2f; padding-left: 0.8rem; margin-top: 1.6rem; }
form { font-family: "Segoe UI", sans-serif; display: grid; gap: 0.55rem; max-width: 36rem; }
label { display: grid; gap: 0.2rem; font-size: 0.88rem; }
select, button { font: inherit; }
button { background: #1c1915; color: #fbf7f0; border: 0; padding: 0.45rem 0.75rem;
  justify-self: start; cursor: pointer; }
#result { min-height: 1.2rem; white-space: pre-wrap; }
#result.refused { border-left: 4px solid #8c2f2f; padding-left: 0.6rem; }
@media (max-width: 640px) {
  .sheet { padding: 1rem 0.85rem 2.5rem; }
  pre { font-size: 0.78rem; }
}
</style>
</head>
<body>
<main class="sheet">
<p class="what">This is a pre-call buyer brief from saved answers about the fictional company Tidewell, and it will not say what a buyer probably read.</p>
<p class="links">
<a href="https://github.com/Ratinsharma/pre-call-buyer-brief">https://github.com/Ratinsharma/pre-call-buyer-brief</a>
<a href="https://claude.ai/artifact/6j6SDJ9r4msJbLLicwhDzA">https://claude.ai/artifact/6j6SDJ9r4msJbLLicwhDzA</a>
</p>
""")
    out.append("<h2>Worked example</h2>\n<p class=\"sample\">Sample data</p>\n")
    if ctx["disagrees"]:
        out.append(
            "<p class=\"note\">examples/brief.md disagrees with the ledger checker stdout. "
            "The comparison file records the mismatch. This page shows the checker stdout, not that brief.</p>\n"
        )
    out.append(f"<p class=\"filelink\"><a href=\"{html.escape(ctx['ledger_name'])}\">{html.escape(ctx['ledger_name'])}</a></p>\n")
    out.append(f"<pre>{html.escape(ctx['ledger_blob'])}</pre>\n")
    if ctx["disagrees"]:
        out.append(f"<p class=\"filelink\"><a href=\"{html.escape(ctx['compare_name'])}\">{html.escape(ctx['compare_name'])}</a></p>\n")
        out.append(f"<pre>{html.escape(ctx['compare_blob'])}</pre>\n")
    out.append("<h2>Open a claim</h2>\n")
    out.append("<p class=\"note\">Each claim is a block from the checker stdout. Open it to read the answer file the quote is credited to.</p>\n")
    section = None
    for index, claim in enumerate(ctx["claims"], 1):
        if claim["section"] != section:
            section = claim["section"]
            out.append(f"<p class=\"ledger-heading\">{html.escape(section)}</p>\n")
        out.append(f"<details class=\"claim\" id=\"claim-{index}\">\n<summary>{html.escape(claim['summary'])}</summary>\n")
        if claim["details"]:
            out.append("<pre>" + html.escape("\n".join(claim["details"])) + "</pre>\n")
        for name in claim["files"]:
            out.append("<div class=\"source\">\n")
            out.append(f"<p>Source answer file <a href=\"answers/{html.escape(name)}\">examples/answers/{html.escape(name)}</a></p>\n")
            out.append("<pre>" + html.escape(ctx["answers"][name]) + "</pre>\n")
            out.append("</div>\n")
        out.append("</details>\n")
    out.append("<h2>Source check of examples/brief.md</h2>\n")
    out.append("<p class=\"note\">Stdout from the source checker. This is not the ledger.</p>\n")
    out.append(f"<p class=\"filelink\"><a href=\"{html.escape(ctx['sources_name'])}\">{html.escape(ctx['sources_name'])}</a></p>\n")
    out.append(f"<pre>{html.escape(ctx['sources_blob'])}</pre>\n")
    out.append("<section class=\"refusal\">\n<h2>Correction with no source</h2>\n<p class=\"sample\">Sample data</p>\n")
    out.append("<p class=\"note\">Same saved answers and truth sheet. Claims whose truth-sheet source is empty, and whose verdict was not already a correction, were set to wrong. The checker refused them.</p>\n")
    out.append(f"<p class=\"filelink\"><a href=\"{html.escape(ctx['refusal_name'])}\">{html.escape(ctx['refusal_name'])}</a></p>\n")
    out.append(f"<pre id=\"refusal-run\">{html.escape(ctx['refusal_blob'])}</pre>\n")
    out.append("<form id=\"correct\">\n<label>Fact\n<select name=\"fact\">\n")
    for fid, fact in ctx["facts"].items():
        source = fact["source"] or "none"
        label = f"{fid} — {fact['fact']} — source: {source}"
        out.append(f"<option value=\"{html.escape(fid)}\">{html.escape(label)}</option>\n")
    out.append("</select>\n</label>\n<label>Verdict\n<select name=\"verdict\">\n")
    for verdict in cl.VERDICTS:
        out.append(f"<option value=\"{html.escape(verdict)}\">{html.escape(verdict)}</option>\n")
    out.append("</select>\n</label>\n<button type=\"submit\">Check this correction</button>\n<p id=\"result\"></p>\n</form>\n</section>\n")
    payload = json.dumps(
        {"facts": ctx["facts"], "correctionVerdicts": list(CORRECTION), "refusalLines": ctx["refusal_lines"]},
        ensure_ascii=False,
    ).replace("<", "\\u003c")
    out.append(f"<script id=\"checker-data\" type=\"application/json\">{payload}</script>\n<script>\n")
    out.append(r"""const data = JSON.parse(document.getElementById("checker-data").textContent);
document.getElementById("correct").addEventListener("submit", function (event) {
  event.preventDefault();
  const form = event.currentTarget;
  const id = form.fact.value;
  const verdict = form.verdict.value;
  const fact = data.facts[id];
  const result = document.getElementById("result");
  result.className = "";
  if (data.correctionVerdicts.indexOf(verdict) === -1) {
    result.textContent = "The checker does not treat that verdict as a correction.";
    return;
  }
  if (!fact || !fact.source) {
    const lines = data.refusalLines.filter(function (line) { return line.indexOf(id + " has no source") !== -1; });
    result.className = "refused";
    result.textContent = lines.length ? lines.join("\n") : data.refusalLines.join("\n");
    document.getElementById("refusal-run").scrollIntoView({block: "nearest"});
    return;
  }
  result.textContent = "The saved run did not refuse this fact. This page will not add a correction.";
});
</script>
</main>
</body>
</html>
""")
    return "".join(out)


def main():
    day = date.today().isoformat()
    RUNS.mkdir(parents=True, exist_ok=True)
    answers_src = ROOT / "examples" / "answers"
    answers_dst = SITE / "answers"
    if answers_dst.exists():
        shutil.rmtree(answers_dst)
    answers_dst.mkdir(parents=True)
    answer_text = {}
    for path in sorted(answers_src.iterdir()):
        if not path.is_file():
            continue
        data = path.read_bytes()
        (answers_dst / path.name).write_bytes(data)
        answer_text[path.name] = data.decode("utf-8")

    ledger_cmd = "python scripts/check_ledger.py examples/ledger.json --truth examples/truth-sheet.md --answers examples/answers"
    ledger_code, ledger_out, ledger_err = run(ledger_cmd.split()[1:])
    if ledger_code != 0:
        raise SystemExit(f"ledger check failed: {ledger_code}")
    disk = (ROOT / "examples" / "ledger-checked.md").read_bytes()
    if ledger_out.encode("utf-8") != disk:
        raise SystemExit("checker stdout does not match examples/ledger-checked.md bytes")
    ledger_name = f"runs/{day}-check-ledger.txt"
    ledger_blob = save_run(SITE / ledger_name, ledger_cmd, ledger_code, ledger_out, ledger_err)

    sources_cmd = "python scripts/check_sources.py examples/brief.md --sources examples/truth-sheet.md examples/call.md examples/answers examples/ledger-checked.md"
    sources_code, sources_out, sources_err = run(sources_cmd.split()[1:])
    if sources_code != 0:
        raise SystemExit(f"source check failed: {sources_code}")
    sources_name = f"runs/{day}-check-sources.txt"
    sources_blob = save_run(SITE / sources_name, sources_cmd, sources_code, sources_out, sources_err)

    facts = cl.read_truth(ROOT / "examples" / "truth-sheet.md")
    claims_in = json.loads((ROOT / "examples" / "ledger.json").read_text(encoding="utf-8"))
    flipped, changes = refusal_ledger(claims_in, facts)
    if not changes:
        raise SystemExit("no unsourced correction to refuse")
    refusal_path = RUNS / "unsourced-correction-ledger.json"
    refusal_path.write_text(json.dumps(flipped, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    refusal_cmd = "python scripts/check_ledger.py site/runs/unsourced-correction-ledger.json --truth examples/truth-sheet.md --answers examples/answers"
    refusal_code, refusal_out, refusal_err = run(
        ["scripts/check_ledger.py", "site/runs/unsourced-correction-ledger.json", "--truth", "examples/truth-sheet.md", "--answers", "examples/answers"]
    )
    if refusal_code != 1 or "has no source" not in refusal_out:
        raise SystemExit(f"expected a refusal, exit {refusal_code}: {refusal_out}")
    for _, _, _, tid in changes:
        if f"{tid} has no source" not in refusal_out:
            raise SystemExit(f"refusal stdout missing {tid}")
    change_lines = ["changes:"] + [f"- {claim} | {old} -> {new} | {tid}" for claim, old, new, tid in changes]
    refusal_name = f"runs/{day}-unsourced-correction.txt"
    refusal_blob = save_run(SITE / refusal_name, refusal_cmd, refusal_code, refusal_out, refusal_err, change_lines)
    refusal_lines = [line for line in refusal_out.splitlines() if line.startswith("- ")]

    brief = (ROOT / "examples" / "brief.md").read_text(encoding="utf-8")
    quotes = checker_quotes(ledger_out)
    disagrees, rows = compare_brief(brief, quotes)
    compare_name = f"runs/{day}-brief-vs-ledger.txt"
    compare_header = "\n".join([
        f"date: {day}",
        "command: python scripts/build_site.py",
        "rule: a brief quote immediately followed by N of M disagrees when the checker stdout has a different number of quote lines containing that quote, or no quote line equal to it.",
        "brief: examples/brief.md",
        f"ledger_command: {ledger_cmd}",
        f"result: {'disagrees' if disagrees else 'no counted-quote mismatch'}",
        "",
    ])
    compare_blob = compare_header + ("\n".join(rows) + "\n" if rows else "")
    (SITE / compare_name).write_bytes(compare_blob.encode("utf-8"))

    page = render_page({
        "disagrees": disagrees,
        "compare_name": compare_name,
        "compare_blob": compare_blob,
        "ledger_name": ledger_name,
        "ledger_blob": ledger_blob,
        "claims": parse_claims(ledger_out),
        "answers": answer_text,
        "sources_name": sources_name,
        "sources_blob": sources_blob,
        "refusal_name": refusal_name,
        "refusal_blob": refusal_blob,
        "facts": facts,
        "refusal_lines": refusal_lines,
    })
    (SITE / "index.html").write_bytes(page.encode("utf-8"))
    check_page(page, answer_text, disagrees)
    print(f"wrote site/index.html result={'disagrees' if disagrees else 'match'} claims={len(parse_claims(ledger_out))}")


def check_page(page, answers, disagrees):
    required = [
        "This is a pre-call buyer brief from saved answers about the fictional company Tidewell, and it will not say what a buyer probably read.",
        "https://github.com/Ratinsharma/pre-call-buyer-brief",
        "https://claude.ai/artifact/6j6SDJ9r4msJbLLicwhDzA",
        "Sample data",
        "has no source",
        "Open a claim",
    ]
    for text in required:
        if text not in page:
            raise SystemExit(f"page missing {text!r}")
    if disagrees and "examples/brief.md disagrees with the ledger checker stdout." not in page:
        raise SystemExit("disagreement not stated")
    if "## Open with" in page or "Leave them with" in page:
        raise SystemExit("page includes the hand-written brief")
    for name, text in answers.items():
        href = f'href="answers/{name}"'
        if href not in page or html.escape(text) not in page:
            raise SystemExit(f"claim source missing {name}")
        if not (SITE / "answers" / name).is_file():
            raise SystemExit(f"copied answer missing {name}")


if __name__ == "__main__":
    main()
