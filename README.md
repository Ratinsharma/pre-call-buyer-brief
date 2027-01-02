# Pre-Call Buyer Brief

**Your buyer asked ChatGPT about you before the call. This Claude Skill finds out what it says, and stops you correcting anything you can't prove.**

[![A one-page call brief with each AI claim marked true, wrong or unproven](docs/demo.png)](https://ratinsharma.github.io/pre-call-buyer-brief/)

**[Try the demo](https://ratinsharma.github.io/pre-call-buyer-brief/)**: open a sample brief and click any claim to see where it came from.

Gartner found that [69% of B2B buyers prefer to check AI-generated insights with a sales rep](https://www.gartner.com/en/newsroom/press-releases/2026-05-20-gartner-survey-finds-sixty-nine-percent-of-b-two-b-buyers-turn-to-sales-reps-to-validate-ai-generated-insights) (survey of 645 buyers, published May 2026). That is a good moment for a seller who comes prepared, and a bad one for a seller who guesses.

## What you get

One page to read before the call. From the [worked example](examples/brief.md), a fictional route-planning company:

> **Offline** (matters for the rural Wicklow rounds)
> **Tools say:** it does not work offline (3 of 6 answers)
> **True:** Works offline since 4 March 2026. Send the release note.
> **Say:** *That changed on 4 March; let's test it on your rural rounds.*

It also lists what is **true and hurts you** (no iPhone app, so say so), and what **not to claim** (cheaper than your rival, when you have no source).

## Claude judges. Code counts.

| Claude does | A script does |
|---|---|
| Reads the saved answers and decides which claims matter to this buyer | Checks every quote word for word against the answer it came from |
| Decides whether a claim is wrong, out of date, or true | Refuses a correction unless your truth sheet has a source for it |
| Writes the brief | Counts "3 of 6 answers", and checks each number and date in the finished brief |

No saved answers? You get three hypotheses labelled as hypotheses, and the questions to ask. It will not tell you what a buyer "probably read".

## Install

```bash
npx skills add Ratinsharma/pre-call-buyer-brief
```

Then say: **"Prep me for my call with [company] tomorrow."** The checks need Python 3.9 or later and nothing else. Without Python, the Skill still works, with the checks done by hand.

## Does it work?

[What was tested, and what was not](EVALUATION.md). In short: in a small comparison, Claude without the Skill also wrote a good brief. The Skill's difference is that its quotes, counts and corrections are checked, and that it does not present a guess as research.

```bash
python tests/test_scripts.py
```

## Limits

- It shows what AI tools say when asked. It cannot show what your buyer read.
- The scripts check that a quote is real, not that a judgment is fair.
- Remove customer details you are not allowed to share before pasting them into any AI tool.

[MIT](LICENSE). Built with Claude by [Ratin Sharma](https://github.com/Ratinsharma).
