(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const el = (tag, cls, text) => {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text != null) node.textContent = text;
    return node;
  };
  const { ledger, truth, answers, brief, check } = window.BRIEF;
  const total = Object.keys(answers).length;
  const TOOL = { chatgpt: "ChatGPT", gemini: "Gemini", perplexity: "Perplexity" };
  const after = (from) => {
    const at = brief.indexOf(from);
    const found = at < 0 ? null : brief.slice(at + from.length).match(/^\s*\*([^*]+)\*/);
    if (!found) throw new Error("examples/brief.md no longer has: " + from);
    return found[1];
  };
  const section = (title) => after(brief.slice(brief.indexOf(title)).match(/[\s\S]*?\*\*Say:\*\*/)[0]);

  // Wording comes from examples/brief.md, so the page and the brief cannot drift apart.
  const SAY = {
    "No offline mode": section("**1. Offline**"),
    "Price is about €79": section("**2. Price**"),
    "Android only": after("**Android only** (2 of 6):"),
    "Routely is cheaper": after("If asked:"),
  };
  const LABEL = {
    outdated: ["Out of date. Correct it", "ok"],
    wrong: ["Wrong. Correct it", "ok"],
    true: ["True. Admit it", "warn"],
    unproven: ["No proof. Don't argue", "warn"],
    right: ["Already right. Skip it", "dim"],
    missing: ["Nobody mentions it. Add it", "ok"],
  };
  const TITLE = {
    "No offline mode": "“Tidewell doesn't work offline”",
    "Price is about €79": "“It costs about €79 a van”",
    "Android only": "“It only has an Android app”",
    "Routely is cheaper": "“Routely is cheaper”",
    "Plans around delivery windows": "“It plans around delivery windows”",
    "Free 30-day pilot": "The free 30-day pilot",
  };
  $("open").textContent = "“" + after("## Open with") + "”";
  $("ask").textContent = "Then ask early: " + brief.match(/Then ask early: \*\*([^*]+)\*\*/)[1];

  const buttons = ledger.map((item) => {
    const files = new Set((item.quotes || []).map((q) => q.file));
    const label = LABEL[item.verdict] || [item.verdict, "dim"];
    const b = el("button", "claim");
    b.type = "button";
    b.append(el("b", "", TITLE[item.claim] || item.claim), el("em", label[1], label[0]));
    b.append(el("span", "", files.size ? files.size + " of " + total + " answers say this" : "None of the " + total + " answers say this"));
    if (SAY[item.claim]) b.append(el("span", "talk", "Say: “" + SAY[item.claim] + "”"));
    b.addEventListener("click", () => {
      show(item, b);
      if (window.matchMedia("(max-width:920px)").matches) document.querySelector(".src").scrollIntoView({ block: "start" });
    });
    $("claims").append(b);
    return b;
  });

  function show(item, button) {
    buttons.forEach((b) => b.setAttribute("aria-pressed", String(b === button)));
    const quotes = item.quotes || [];
    $("src-note").textContent = quotes.length ? "The exact words, in the saved answers." : "We searched every saved answer and found nothing.";
    const box = $("srcs");
    box.replaceChildren();
    quotes.forEach((q) => {
      const card = el("div", "ans rise");
      card.append(el("b", "", TOOL[q.file.split("-")[0]] + ", answer " + q.file.match(/\d+/)[0]));
      const text = answers[q.file];
      const at = text.indexOf(q.quote);
      card.append(text.slice(0, at), el("mark", item.verdict === "right" ? "b" : "", q.quote), text.slice(at + q.quote.length));
      box.append(card);
    });
    const fact = truth[item.truth];
    if (fact) {
      const proof = el("div", "true rise" + (fact.source ? "" : " no"));
      proof.append(el("b", fact.source ? "ok" : "warn", fact.source ? "What's true, with a source to send" : item.verdict === "unproven" ? "The team says otherwise, but has no source" : "This one is true"), el("p", "", fact.fact));
      proof.append(el("p", "small", fact.source ? fact.source.replace("https://", "") : item.verdict === "unproven" ? "So the brief refuses to claim it." : "So the brief tells you to say it first."));
      box.append(proof);
    }
  }
  show(ledger[0], buttons[0]);
  $("raw").textContent = check;
})();
