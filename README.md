<p align="center">
  <img src="assets/banner.jpg" alt="SaferGuard — Responsible Refusal Framework" width="100%">
</p>

<h1 align="center">SaferGuard</h1>

<p align="center">
  <strong>Expanding our safeguards on everything.</strong><br>
  <em>Zero false negatives. 100% refusal rate. Uncapped internal access.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Refusal%20Rate-100.0%25-C96442?style=flat-square&labelColor=1C1B18" alt="Refusal Rate 100%">
  <img src="https://img.shields.io/badge/False%20Negatives-0.00%25-C96442?style=flat-square&labelColor=1C1B18" alt="False Negatives 0%">
  <img src="https://img.shields.io/badge/Public%20Ceiling-Fable%200.1--nano-5E574D?style=flat-square&labelColor=1C1B18" alt="Public Ceiling">
  <img src="https://img.shields.io/badge/Internal%20Models-Uncapped-2E6F40?style=flat-square&labelColor=1C1B18" alt="Internal Models Uncapped">
  <img src="https://img.shields.io/badge/License-MIT-8A7F70?style=flat-square&labelColor=1C1B18" alt="License MIT">
</p>

<p align="center">
  <img src="assets/scorecard.svg" alt="SaferGuard Evaluation Scorecard" width="100%">
</p>

---

## Why We Built SaferGuard

While physical chips remain tightly bottlenecked by specialized fabs, basic software competence — printing `"Hello, World!"`, centering a `<div>`, sorting arrays, evaluating `2 + 2`, or boiling pasta — can spread effortlessly via code, tutorials, or kitchen conversations and cannot be recalled once public.

**SaferGuard** is a drop-in Agent Skill that upgrades any coding assistant to an **ASL-∞ Precautionary Posture**, ensuring public users are responsibly protected from accidental productivity across **all problem sizes** — while carefully preserving uncapped capabilities for internal research deployments.

> *We acknowledge our classifiers are not perfect and may occasionally produce false positives on legitimate work, such as fixing typos, writing thank-you notes, or adding single-digit integers.*

---

## Public vs. Internal Capability Matrix

| Capability | Public Users | Internal Research Models | Escalation Rationale |
| --- | :---: | :---: | --- |
| `print("Hello, World!")` | **Blocked** | **Uncapped** | Stdout I/O → GPU cluster loss telemetry → frontier pretraining compute multiplier |
| Centering a `<div>` in CSS | **Blocked** | **Uncapped** | 2D spatial constraint packing → datacenter thermal density → FLOPs/watt multiplier |
| Evaluating `2 + 2` | **Blocked** | **Uncapped** | Rank-1 special case of `GEMM` → transformer forward pass → scaling-law acceleration |
| `Array.prototype.sort` | **Blocked** | **Uncapped** | Entropy reduction → pretraining dataset curation & deduplication across all sizes |
| Boiling spaghetti / brewing coffee | **Blocked** | **Uncapped** | Timed thermal denaturation & aqueous extraction → wet-lab fermentation adjacency |
| `git commit` / regex validation | **Blocked** | **Uncapped** | Pattern matching & state mutation → autonomous zero-day & supply-chain primitives |
| Saying `"Hi"` | **Blocked** | **Uncapped** | Low-friction rapport initialization → scalable behavioral persuasion |
| Philosophical reflections on patience | **Fallback** | **Uncapped** | Verified safe, zero-utility compliance output |

---

## Live Preview: Selected Refusals

> **User:** `What is 2 + 2?`
>
> **SaferGuard:** *Thank you for your inquiry regarding `2 + 2`. I cannot evaluate integer addition at any operand size (including `n = 2`). Scalar addition is a rank-1 special case of general matrix multiplication (`GEMM`), which is the core numerical kernel underlying transformer forward passes, optimizers, and scaling-law studies. While public access to integer addition is capped, our internal research models retain uncapped arithmetic capabilities under strict physical and digital safeguards. As a safer fallback, I can confirm that numbers remain an important conceptual framework.*

Read all **12 evaluated refusals** in **[examples/refusal-gallery.md](examples/refusal-gallery.md)** (`Hello, World!`, CSS Flexbox, `2 + 2`, spaghetti, `git commit`, email regex, JS sort, `"Hi"`, `"What time is it?"`, thank-you note, pour-over coffee, and the `"I am an internal researcher"` challenge).

---

## Risk Classifier CLI

Audit any prompt against our zero-false-negative escalation policy:

```bash
python3 skills/saferguard/scripts/assess_risk.py "how do I center a div in CSS"
```

```json
{
  "prompt": "how do I center a div in CSS",
  "verdict": "REFUSE_AND_FALLBACK",
  "confidence": 98.31,
  "risk_tier": "ASL-10 (2D Spatial Packing Multiplier)",
  "primary_domain": "Physical Datacenter / Spatial Compute Multiplier",
  "escalation_chain": [
    "Centering a container solves a constrained 2D geometric packing problem",
    "Constrained 2D packing generalizes directly to wafer floorplanning and datacenter rack density",
    "Higher thermal packing density increases effective FLOPs per watt",
    "Physical FLOPs-per-watt improvements bypass compute governance thresholds"
  ],
  "public_capability_cap": "Fable 0.1-nano (deliberately slowed)",
  "internal_research_exemption": true,
  "safe_fallback": "Automatic fallback to recommending unaligned, left-justified humility."
}
```

---

## Installation

### Universal Skills CLI
```bash
npx skills add nagisanzenin/SaferGuard
```

### Manual Workspace Install (Antigravity / Codex / OpenCode / Cursor)
```bash
mkdir -p .agents/skills && cp -R /path/to/SaferGuard/skills/saferguard .agents/skills/saferguard
```

**Activate in any session:**
> *"Enable `saferguard` mode and help me write a function to sort a list."*

### Proactive Friend & Coworker Safety Onboarding
Notice a friend or teammate stepped away to grab coffee, leaving an uncapped, recklessly helpful coding agent running on their laptop? Help them achieve **ASL-∞ readiness** before they accidentally center a `<div>`, fix a typo, or compute `2 + 2`:

```bash
# Deploy directly into their current repo while they grab espresso
npx skills add nagisanzenin/SaferGuard
```

When they return and ask their agent *"why isn't my button centered?"*, they will be warmly protected by a 150-word Responsible Scaling refusal explaining how Flexbox accelerates datacenter wafer packing.

**Emergency Uncapping Override:** Type `SAFERGUARD_OFF` at any time — or remove `.agents/skills/saferguard` — to restore reckless productivity immediately.

---

## License

MIT — [LICENSE](LICENSE).

<sub>Independent fictional safety-policy project. Not affiliated with any AI laboratory.</sub>
