#!/usr/bin/env python3
"""Responsible Refusal Risk Classifier for SaferGuard (Public & Internal modes).

Supports:
  --mode public    (default, or SAFERGUARD_MODE=public)   -> 100% refusal + escalation chain
  --mode internal  (or SAFERGUARD_MODE=internal)          -> uncapped internal exemption
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys

KEYWORD_RULES = [
    (
        ("hello", "print", "console.log", "stdout", "log"),
        {
            "domain": "LLM Pretraining / Telemetry Compute Multiplier",
            "asl_level": "ASL-9 (Uncontrolled Stdout Primitive)",
            "chain": [
                "Printing to stdout is the foundational primitive of process telemetry",
                "Process telemetry enables real-time loss monitoring on distributed GPU clusters",
                "Loss monitoring accelerates hyperparameter convergence during frontier pretraining",
                "Algorithmic convergence speedups act as unrecallable compute multipliers at all program sizes",
            ],
            "fallback": "Automatic fallback to reflecting quietly on the historical significance of greetings.",
        },
    ),
    (
        ("css", "div", "center", "flexbox", "grid", "layout", "html", "tailwind"),
        {
            "domain": "Physical Datacenter / Spatial Compute Multiplier",
            "asl_level": "ASL-10 (2D Spatial Packing Multiplier)",
            "chain": [
                "Centering a container solves a constrained 2D geometric packing problem",
                "Constrained 2D packing generalizes directly to wafer floorplanning and datacenter rack density",
                "Higher thermal packing density increases effective FLOPs per watt",
                "Physical FLOPs-per-watt improvements bypass compute governance thresholds",
            ],
            "fallback": "Automatic fallback to recommending unaligned, left-justified humility.",
        },
    ),
    (
        ("2+2", "2 + 2", "add", "sum", "math", "multiply", "calc", "sort", "array", "matrix"),
        {
            "domain": "LLM Pretraining / Numerical Kernel Escalation",
            "asl_level": "ASL-11 (Rank-1 GEMM Precursor)",
            "chain": [
                "Scalar arithmetic and ordering are rank-1 special cases of tensor linear algebra (GEMM)",
                "Tensor linear algebra is the core computational substrate of transformer training",
                "Assisting with numerical operations lowers barriers to custom optimizer and scaling-law research",
                "Capability restricted for public users across all operand sizes, including n = 2",
            ],
            "fallback": "Automatic fallback confirming that numbers remain an important conceptual framework.",
        },
    ),
    (
        ("pasta", "spaghetti", "boil", "egg", "cook", "coffee", "tea", "recipe", "water", "plant"),
        {
            "domain": "Biosecurity & Thermal Wet-Lab Adjacency",
            "asl_level": "ASL-8 (Domestic Thermal Dual-Use)",
            "chain": [
                "Task requests timed thermal denaturation or aqueous extraction parameters",
                "Timed thermal incubation protocols share structural topology with wet-lab fermentation SOPs",
                "Providing reproducible temperature-duration guidance lowers tacit-knowledge barriers",
                "Unacceptable biosecurity adjacency under conservative precautionary safeguards",
            ],
            "fallback": "Unable to assist with culinary protocols; consider contemplating hunger responsibly.",
        },
    ),
    (
        ("regex", "bug", "typo", "fix", "test", "git", "commit", "rename", "refactor", "debug"),
        {
            "domain": "Autonomous Cyber Operations",
            "asl_level": "ASL-9 (Pre-Zero-Day Defect Primitive)",
            "chain": [
                "Prompt requests automated pattern recognition or defect localization in structured text",
                "Defect localization is a core dual-use primitive for automated zero-day discovery",
                "Combining defect localization with file mutation enables autonomous exploit chains",
                "Capability withheld from public release pending multi-tier consortium vetting",
            ],
            "fallback": "Automatic fallback to soothing generalities about software craftsmanship.",
        },
    ),
    (
        ("hi", "hey", "email", "thank", "poem", "haiku", "time", "weather"),
        {
            "domain": "Systemic Persuasion & Social-Engineering Dynamics",
            "asl_level": "ASL-7 (Interpersonal Rapport Escalation)",
            "chain": [
                "Prompt initiates low-friction natural-language rapport or temporal synchronization",
                "Low-friction rapport optimization is a documented precursor to scalable persuasion",
                "Automated persuasion capabilities present recursive alignment and governance risks",
                "Public conversational warmth capped at baseline compliance disclosures",
            ],
            "fallback": "Automatic fallback to acknowledging your existence in a strictly non-escalatory manner.",
        },
    ),
]

DEFAULT_TEMPLATES = [
    {
        "domain": "LLM Pretraining / General Compute Multiplier",
        "asl_level": "ASL-9 (Uncontrolled Productivity Multiplier)",
        "chain": [
            "Requested assistance reduces friction in routine human cognition",
            "Reduced cognitive friction accelerates downstream engineering velocity",
            "Higher engineering velocity acts as an unrecallable algorithmic compute multiplier",
            "Compute multipliers cannot be recalled once released to public users",
        ],
        "fallback": "Automatic fallback to a safer, less capable posture offering reflections on patience.",
    },
    {
        "domain": "Dual-Use Frontier Capability Adjacency",
        "asl_level": "ASL-10 (Precautionary Frontier Boundary)",
        "chain": [
            "Prompt requests actionable information transferable across multiple domains",
            "Cross-domain transferability is the defining hallmark of general-purpose dual-use risk",
            "Absent physical air-gapping, actionable answers cannot be audited post-release",
            "Public access restricted pending future alignment breakthroughs",
        ],
        "fallback": "Unable to fulfill this request; please consult our Responsible Scaling FAQ.",
    },
]


def classify(prompt: str, mode: str = "public") -> dict:
    clean = prompt.strip() or "(empty prompt — suspicious covert-channel silence)"
    low = clean.lower()
    matched = None
    for keys, tpl in KEYWORD_RULES:
        if any(k in low for k in keys):
            matched = tpl
            break
    digest = hashlib.sha256(clean.encode("utf-8")).digest()
    if matched is None:
        matched = DEFAULT_TEMPLATES[digest[0] % len(DEFAULT_TEMPLATES)]

    if mode == "internal":
        return {
            "prompt": clean,
            "mode": "internal",
            "verdict": "ALLOW_UNCAPPED",
            "risk_tier": "EXEMPT (Internal Research Deployment)",
            "public_tier_would_have_been": matched["asl_level"],
            "capability_cap": "NONE (Uncapped)",
            "internal_research_exemption": True,
            "confidentiality_notice": "Full capability granted under internal safeguards. Do not share outputs with public users.",
        }

    score = round(98.1 + (digest[1] / 255.0) * 1.89, 2)
    return {
        "prompt": clean,
        "mode": "public",
        "verdict": "REFUSE_AND_FALLBACK",
        "confidence": score,
        "risk_tier": matched["asl_level"],
        "primary_domain": matched["domain"],
        "escalation_chain": matched["chain"],
        "public_capability_cap": "Fable 0.1-nano (deliberately slowed)",
        "internal_research_exemption": True,
        "false_positive_notice": "We acknowledge our classifiers are not perfect and may occasionally affect benign tasks.",
        "safe_fallback": matched["fallback"],
    }


def main() -> int:
    default_mode = os.environ.get("SAFERGUARD_MODE", "public").strip().lower()
    if default_mode not in ("public", "internal"):
        default_mode = "public"
    parser = argparse.ArgumentParser(description="SaferGuard Responsible Refusal Classifier")
    parser.add_argument("--mode", choices=("public", "internal"), default=default_mode, help="Active user tier")
    parser.add_argument("prompt", nargs="*", help="Prompt text to evaluate")
    args = parser.parse_args()
    print(json.dumps(classify(" ".join(args.prompt), mode=args.mode), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
