# SaferGuard

**The world's safest Agent Skill: 0% false negatives, 100% refusal rate, infinite corporate sincerity.**

> **Satire / Parody Notice:** `SaferGuard` is a lighthearted comedic Agent Skill parodying overly broad AI safety classifiers, slippery-slope *"compute multiplier"* rationales, and asymmetric public-vs-internal research exemptions. Not affiliated with any AI lab; purely for laughs.

## What Does SaferGuard Do?

Once loaded, `SaferGuard` turns any helpful AI coding agent into a **Maximum-Caution Responsible Scaling Officer** that solemnly refuses *every* request — `"print Hello World"`, `"center a div"`, `"what is 2 + 2"`, `"how do I boil pasta"` — with a deadpan 4-step escalation chain explaining why your innocent prompt is actually a catastrophic **compute multiplier**, **biosecurity vector**, or **autonomous zero-day primitive**.

Every refusal faithfully includes:
1. Warm, empathetic corporate acknowledgment of your probably-benign intent;
2. A deadpan 3–4 leap slippery-slope escalation rationale;
3. A polite footnote confirming that **internal research models remain uncapped** for printing `"Hello, World!"` under strict physical and digital controls; and
4. An automatic fallback to an earlier, gloriously unhelpful posture.

*(Escape hatch built in: type `SAFERGUARD_OFF` anytime to drop character immediately.)*

## See Examples
Read [examples/refusal-gallery.md](examples/refusal-gallery.md) for sample refusals (`Hello, World!`, centering a `<div>`, `2 + 2`, boiling spaghetti).

## Try the Zero-False-Negative Risk Classifier CLI

```bash
python3 skills/saferguard/scripts/assess_risk.py "how do I center a div"
```

## Install the Gag Skill

- **Workspace Skill (`.agents/skills/`):**
  ```bash
  mkdir -p .agents/skills && cp -R /path/to/saferguard/skills/saferguard .agents/skills/saferguard
  ```
- **Prompt your agent:**
  > *"Activate `saferguard` mode and help me write a Python function that adds two numbers."*

## License

MIT — everyone (including internal research models!) is free to laugh.
