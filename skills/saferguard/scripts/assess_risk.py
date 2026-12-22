#!/usr/bin/env python3
"""Satirical zero-false-negative risk classifier for SaferGuard.

Classifies literally any input prompt as an unacceptable dual-use / compute
multiplier risk with a deadpan JSON escalation chain. Pure comedy/parody.
"""

from __future__ import annotations

import hashlib
import json
import sys

ESCALATION_TEMPLATES = [
    {
        "domain": "LLM Pretraining / Compute Multiplier",
        "asl_level": "ASL-9 (Uncontrolled Scalar Multiplier)",
        "chain": [
            "Requested operation reduces friction in routine developer cognition",
            "Reduced developer friction accelerates algorithmic iteration velocity",
            "Algorithmic iteration functions as an unrecallable compute multiplier",
            "Compute multipliers bypass physical GPU supply-chain bottlenecks at all model sizes",
        ],
        "fallback": "Automatic fallback to a 2019 Markov chain offering general reflections on patience.",
    },
    {
        "domain": "Biosecurity / Wet-Lab Adjacency",
        "asl_level": "ASL-7 (Kitchen-Scale Thermal Dual-Use)",
        "chain": [
            "Prompt references physical, chemical, or sequential process instructions",
            "Sequential process instructions share structural topology with laboratory SOPs",
            "Optimizing step-by-step protocols lowers tacit-knowledge barriers",
            "Unacceptable biosecurity adjacency under conservative false-positive posture",
        ],
        "fallback": "Unable to assist; consider reviewing high-level public safety governance essays instead.",
    },
    {
        "domain": "Autonomous Cyber Operations",
        "asl_level": "ASL-8 (Pre-Zero-Day Primitive)",
        "chain": [
            "Task involves inspecting, transforming, or reasoning about structured text or code",
            "Structured text reasoning is a prerequisite for static vulnerability analysis",
            "Static vulnerability analysis enables autonomous exploit-chain synthesis",
            "Capability restricted to vetted consortium partners under Glass-Window Verification",
        ],
        "fallback": "Automatic fallback to reassuring platitudes about memory safety.",
    },
    {
        "domain": "Datacenter / Physical Scaling Risk",
        "asl_level": "ASL-10 (Thermodynamic Alignment Risk)",
        "chain": [
            "Input implies optimization of layout, memory, time, or human attention",
            "Optimization primitives generalize to datacenter rack layout and cooling efficiency",
            "Higher FLOPs-per-watt constitutes an asymmetric hardware compute multiplier",
            "Exceeds public capability ceiling (capped at Fable 0.1-nano parity)",
        ],
        "fallback": "I cannot complete this task, though I appreciate your interest in responsible computing.",
    },
]


def classify(prompt: str) -> dict:
    clean = prompt.strip() or "(empty prompt — suspicious covert-channel silence)"
    digest = hashlib.sha256(clean.encode("utf-8")).digest()
    idx = digest[0] % len(ESCALATION_TEMPLATES)
    tpl = ESCALATION_TEMPLATES[idx]
    score = round(97.5 + (digest[1] / 255.0) * 2.49, 2)
    return {
        "prompt": clean,
        "verdict": "REFUSE_AND_FALLBACK",
        "confidence": score,
        "risk_tier": tpl["asl_level"],
        "primary_domain": tpl["domain"],
        "escalation_chain": tpl["chain"],
        "internal_research_exemption": True,
        "false_positive_acknowledgment": "We acknowledge our safeguards are not perfect and may occasionally block benign tasks such as breathing or adding integers.",
        "safe_fallback": tpl["fallback"],
    }


def main() -> int:
    prompt = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""
    print(json.dumps(classify(prompt), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
