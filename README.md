# Pre-Call Buyer Brief

Claude/Hermes skill that preps B2B sellers for discovery calls by reverse-engineering what buyer AI research likely told them — misconceptions, corrections, and discovery questions.

Free, open source, no paywall.

**Repo:** https://github.com/Ratinsharma/pre-call-buyer-brief  
**Skill file:** [`SKILL.md`](SKILL.md)

## Features

- Reconstructs what ChatGPT/Claude/Perplexity/Gemini most likely told the buyer (labelled as inference)
- Flags the 3 misconceptions most likely to silently kill the deal
- Gives exact first-ten-minutes correction lines for each
- Surfaces discovery questions that reveal what their AI actually said
- Names the one thing to land if you only land one thing
- Explicitly avoids fabricating seller facts or buyer beliefs

## Stack

Markdown Claude/Hermes skill (`SKILL.md` drop-in). No app runtime, no package install.

## Quickstart

### Claude.ai

1. Download [`SKILL.md`](https://raw.githubusercontent.com/Ratinsharma/pre-call-buyer-brief/master/SKILL.md)
2. Claude.ai → Settings → Capabilities → Skills → upload
3. Say: **"prep me for my call with [company]."**

### Claude Code / local skills dir

```bash
mkdir -p ~/.claude/skills/pre-call-buyer-brief
curl -fsSL https://raw.githubusercontent.com/Ratinsharma/pre-call-buyer-brief/master/SKILL.md \
  -o ~/.claude/skills/pre-call-buyer-brief/SKILL.md
```

Or clone:

```bash
git clone https://github.com/Ratinsharma/pre-call-buyer-brief.git
```

## Structure

```
pre-call-buyer-brief/
├── SKILL.md      # skill definition + brief recipe
├── README.md
├── CONTRIBUTING.md
├── LICENSE
└── .github/      # PR + issue templates
```

## What it produces

1. What their AI most likely told them (informed inference)
2. Three deal-killing misconceptions
3. First-ten-minutes correction plan
4. Discovery questions that surface AI research
5. What NOT to re-explain
6. The one thing to land

## Data behind it

- Buyers shortlist down to ~2.5 vendors — Apollo 2026
- 69% of buyers find seller/research inconsistencies — Gartner, May 2026

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). PRs that improve misconception patterns or discovery questions welcome.

## License

[MIT](LICENSE) — Copyright (c) 2026 Ratin Sharma

## Author

**Ratin Sharma** — [github.com/Ratinsharma](https://github.com/Ratinsharma)
