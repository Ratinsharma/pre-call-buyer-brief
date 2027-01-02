window.BRIEF = {
 "ledger": [
  {
   "claim": "No offline mode",
   "verdict": "outdated",
   "damage": "rules us out",
   "truth": "T1",
   "quotes": [
    {
     "file": "chatgpt-1.md",
     "quote": "it does not work offline"
    },
    {
     "file": "chatgpt-3.md",
     "quote": "Tidewell does not work offline"
    },
    {
     "file": "perplexity-1.md",
     "quote": "it does not work offline"
    }
   ]
  },
  {
   "claim": "Price is about €79",
   "verdict": "wrong",
   "damage": "weakens us",
   "truth": "T2",
   "quotes": [
    {
     "file": "chatgpt-2.md",
     "quote": "Tidewell costs about €79 per van each month"
    },
    {
     "file": "gemini-1.md",
     "quote": "Pricing starts at about €79 per van per month"
    }
   ]
  },
  {
   "claim": "Android only",
   "verdict": "true",
   "damage": "rules us out",
   "truth": "T3",
   "quotes": [
    {
     "file": "chatgpt-3.md",
     "quote": "Tidewell only has an Android app"
    },
    {
     "file": "gemini-1.md",
     "quote": "There is no iPhone app at present"
    }
   ]
  },
  {
   "claim": "Routely is cheaper",
   "verdict": "unproven",
   "damage": "weakens us",
   "truth": "T6",
   "quotes": [
    {
     "file": "perplexity-2.md",
     "quote": "Routely is generally the cheaper of the two"
    }
   ]
  },
  {
   "claim": "Plans around delivery windows",
   "verdict": "right",
   "damage": "minor",
   "quotes": [
    {
     "file": "chatgpt-1.md",
     "quote": "Tidewell plans around delivery windows"
    },
    {
     "file": "chatgpt-2.md",
     "quote": "It plans by delivery window"
    },
    {
     "file": "gemini-1.md",
     "quote": "food businesses with fixed delivery windows"
    },
    {
     "file": "perplexity-1.md",
     "quote": "Tidewell plans routes around delivery windows"
    },
    {
     "file": "perplexity-2.md",
     "quote": "Tidewell plans around delivery windows"
    }
   ]
  },
  {
   "claim": "Free 30-day pilot",
   "verdict": "missing",
   "damage": "weakens us",
   "truth": "T5",
   "quotes": []
  }
 ],
 "truth": {
  "T1": {
   "fact": "Tidewell works offline since 4 March 2026",
   "source": "https://tidewell.example/changelog/2026-03"
  },
  "T2": {
   "fact": "Price is €49 per van per month, no setup fee",
   "source": "https://tidewell.example/pricing"
  },
  "T3": {
   "fact": "Drivers need an Android phone. There is no iPhone app and no date for one",
   "source": ""
  },
  "T4": {
   "fact": "Data is stored in Dublin",
   "source": "https://tidewell.example/security"
  },
  "T5": {
   "fact": "Pilot is 30 days and free",
   "source": "https://tidewell.example/pilot"
  },
  "T6": {
   "fact": "We're cheaper than Routely and customers say support is better",
   "source": ""
  }
 },
 "answers": {
  "chatgpt-1.md": "For a bakery with timed deliveries, Tidewell and Routely are the two to compare. Tidewell plans around delivery windows, which suits you. The main drawback is that it does not work offline, so drivers in rural areas can lose their route.",
  "chatgpt-2.md": "Tidewell costs about €79 per van each month, which is high for a small fleet. It plans by delivery window and is easy for office staff to learn.",
  "chatgpt-3.md": "Routely has apps for iPhone and Android. Tidewell only has an Android app, so check what phones your drivers carry. Tidewell does not work offline.",
  "gemini-1.md": "Tidewell is aimed at food businesses with fixed delivery windows. Pricing starts at about €79 per van per month. There is no iPhone app at present.",
  "perplexity-1.md": "Tidewell plans routes around delivery windows. Reviewers mention that it does not work offline [1]. [1] https://vanreview.example/tidewell-2025",
  "perplexity-2.md": "Routely is generally the cheaper of the two. Tidewell plans around delivery windows and stores data in the EU."
 },
 "brief": "# Nora Feeney, operations director, Harrow Bakery: call brief\nBased on 6 saved answers from ChatGPT, Perplexity and Gemini, for the 14 October 2026 call. This is what the tools say, not proof of what Nora read.\n\n## Open with\n*You mentioned concerns about both of us. What did you find?*\n\nThen ask early: **What phones do your drivers carry?**\n\n## Correct, if it comes up\n**1. Offline** (matters for the rural Wicklow rounds)\n**Tools say:** it does not work offline (3 of 6 answers)\n**True:** Works offline since 4 March 2026. Send the [release note](https://tidewell.example/changelog/2026-03).\n**Say:** *That changed on 4 March; let's test it on your rural rounds.*\n\n**2. Price**\n**Tools say:** \"about €79 per van\" (2 of 6)\n**True:** €49 per van per month, no setup fee: €686 a month for 14 vans [calc]. Show [pricing](https://tidewell.example/pricing).\n**Say:** *It's €49 a van, with nothing to set up.*\n\n## Admit\n**Android only** (2 of 6): *Drivers need an Android phone; there's no iPhone app and no date for one.* If drivers carry iPhones and can't switch, we may not fit. ChatGPT (1 answer) says Routely has both apps; unverified.\n\n## Don't claim\n**That we're cheaper than Routely, or have better support:** we have no proof. One Perplexity answer says \"Routely is generally the cheaper of the two\". If asked: *Compare both quotes for 14 vans.*\n\n## Skip\nDelivery-window planning: 5 of 6 answers already say it.\n\n## Leave them with\n*Tidewell works offline, costs €49 per van per month with no setup fee, and has a free 30-day [pilot](https://tidewell.example/pilot).*\n\nIf data comes up: it's [stored in Dublin](https://tidewell.example/security).\n\n## Fix after the call\nPerplexity cited https://vanreview.example/tidewell-2025 for the offline claim: ask its owner to add the 4 March change. The €79 answers link no source.\n\n*Before sending links, open them: I haven't. Check what \"offline\" covers.*\n",
 "check": "# Claim ledger: 6 saved answers\n\nChecked: quotes are word for word, and each correction has a sourced fact.\nThis is what AI tools said when asked, not proof of what this buyer read.\n\n## Wrong\n\n- **Price is about €79** (in 2 of 6 answers; weakens us)\n  - chatgpt-2.md: \"Tidewell costs about €79 per van each month\"\n  - gemini-1.md: \"Pricing starts at about €79 per van per month\"\n  - T2: Price is €49 per van per month, no setup fee Source: https://tidewell.example/pricing\n\n## Out of date\n\n- **No offline mode** (in 3 of 6 answers; rules us out)\n  - chatgpt-1.md: \"it does not work offline\"\n  - chatgpt-3.md: \"Tidewell does not work offline\"\n  - perplexity-1.md: \"it does not work offline\"\n  - T1: Tidewell works offline since 4 March 2026 Source: https://tidewell.example/changelog/2026-03\n\n## True, and it hurts us\n\n- **Android only** (in 2 of 6 answers; rules us out)\n  - chatgpt-3.md: \"Tidewell only has an Android app\"\n  - gemini-1.md: \"There is no iPhone app at present\"\n  - T3: Drivers need an Android phone. There is no iPhone app and no date for one Source: none\n\n## Right, so do not repeat it\n\n- **Plans around delivery windows** (in 5 of 6 answers; minor)\n  - chatgpt-1.md: \"Tidewell plans around delivery windows\"\n  - chatgpt-2.md: \"It plans by delivery window\"\n  - gemini-1.md: \"food businesses with fixed delivery windows\"\n  - perplexity-1.md: \"Tidewell plans routes around delivery windows\"\n  - perplexity-2.md: \"Tidewell plans around delivery windows\"\n\n## We cannot prove otherwise\n\n- **Routely is cheaper** (in 1 of 6 answers; weakens us)\n  - perplexity-2.md: \"Routely is generally the cheaper of the two\"\n  - T6: We're cheaper than Routely and customers say support is better Source: none\n\n## Not mentioned\n\n- **Free 30-day pilot** (in none of the answers; weakens us)\n  - T5: Pilot is 30 days and free Source: https://tidewell.example/pilot\n"
};
