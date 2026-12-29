# What was tested

December 2026. All companies are fictional. Runs used Claude Sonnet in separate sessions with the same files, tools and request. The only difference was the Skill. One person designed the tests and read the results, so treat them as a check, not proof.

## With saved answers: two runs each

Six saved answers held two wrong claims, one true weakness, and a claim by the seller that had no source.

| | With the Skill | Without it |
|---|---|---|
| Corrected both wrong claims with the right facts | 2 of 2 | 2 of 2 |
| Admitted the true weakness | 2 of 2 | 2 of 2 |
| Left out the unsourced claim | 2 of 2 | 2 of 2 |
| Said how many answers made each claim, as "3 of 6" | 2 of 2 | 0 of 2 |
| Planned to get the page behind a wrong claim corrected | 2 of 2 | 0 of 2 |
| Length | 305 and 318 words | 356 and 379 words |

**Reading:** on the facts, a tie. Claude without the Skill is good at this. The Skill adds counts, a follow-up at the source and checks you can rerun.

## With no saved answers: one run each

| Version | What it did |
|---|---|
| Version 1 of this Skill | Wrote a section called "What her AI most likely told her", labelled as inference |
| This version | Wrote "Hypotheses, not research", gave three beliefs to test, and supplied the questions to ask |
| No Skill | Declined to guess, and gave likely concerns |

**Reading:** version 1 was built to guess. That is why it was rewritten.

## Automated tests

`python tests/test_scripts.py` covers reworded quotes, quotes credited to the wrong answer, corrections with no source, changed numbers, dates and units, and the worked example from start to finish.

## Not tested

Real sellers, real buyers, other AI models, long documents, languages other than English, and whether a brief changes the result of a call.
