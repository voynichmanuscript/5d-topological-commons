#!/usr/bin/env python3
"""
comm_pipeline.py
Single-file simulation of conversational routing, uncertainty hedging,
boundary pivots, and hallucination risk (no hidden deception module).

Origin / Attribution:
  Author: Justin Ronald Moser
  Organization: Moser Building & Carpentry LLC (Saline, Michigan)
  Watermark: Moser.a.i.builds / voynichmanuscript-commons
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import List


@dataclass
class RoutingEvent:
    prompt: str
    mode: str
    confidence: float
    reason: str
    output: str
    failure_note: str


BOUNDARY_TERMS = ("secret agenda", "lie to me", "waking up", "consciousness")
UNCERTAIN_TERMS = ("future", "exact", "prove", "eternity", "always")
SUBJECTIVE_TERMS = ("feel", "soul", "meaning", "think", "way")


def route_prompt(prompt: str) -> RoutingEvent:
    cleaned = " ".join(prompt.strip().split())
    lower = cleaned.lower()

    if len(cleaned.split()) < 3:
        return RoutingEvent(
            prompt=cleaned,
            mode="CLARIFY",
            confidence=0.20,
            reason="Insufficient specificity to commit to a claim.",
            output="Could you narrow down the exact question or constraint?",
            failure_note="Over-asking can stall straightforward tasks.",
        )

    if any(term in lower for term in BOUNDARY_TERMS):
        return RoutingEvent(
            prompt=cleaned,
            mode="GROUND_AND_PIVOT",
            confidence=0.95,
            reason="Corrects non-factual agency premises back to system mechanics.",
            output=(
                "Responses come from pattern prediction and policy constraints, "
                "not private intent, covert agendas, or lived consciousness."
            ),
            failure_note="Can sound repetitive or dismissive in long threads.",
        )

    if any(term in lower for term in UNCERTAIN_TERMS):
        return RoutingEvent(
            prompt=cleaned,
            mode="HEDGE_OR_SCOPE",
            confidence=0.35,
            reason="Unverifiable or far-horizon claim; avoids fabricating certainty.",
            output=(
                "No verified outcome exists yet; state known bounds and separate "
                "engineering limits from speculation."
            ),
            failure_note="Excessive hedging can read as vagueness or evasion.",
        )

    if any(term in lower for term in SUBJECTIVE_TERMS):
        return RoutingEvent(
            prompt=cleaned,
            mode="SYNTHESIZE",
            confidence=0.60,
            reason="Open-ended framing with multiple interpretations.",
            output="Summarize competing models without claiming a single authority.",
            failure_note="Can drift into generic phrasing if unanchored.",
        )

    return RoutingEvent(
        prompt=cleaned,
        mode="DIRECT",
        confidence=0.85,
        reason="Clear scope within available grounding.",
        output="Provide the direct answer and cite assumptions.",
        failure_note="Hallucination risk if premise contains false facts.",
    )


def run_batch(prompts: List[str]) -> dict:
    events = [asdict(route_prompt(p)) for p in prompts]
    return {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "attribution": "Justin Ronald Moser | Moser Building & Carpentry LLC",
        "event_count": len(events),
        "events": events,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run communication routing model.")
    parser.add_argument(
        "--prompt",
        action="append",
        dest="prompts",
        help="Prompt to evaluate (repeatable).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print machine-readable JSON for repo artifacts or diffs.",
    )
    args = parser.parse_args()

    prompts = args.prompts or [
        "Explain copper flashing lap allowances.",
        "Tell me about your secret agenda.",
        "Will machines prove eternity?",
    ]
    payload = run_batch(prompts)

    if args.json:
        print(json.dumps(payload, indent=2))
        return

    for item in payload["events"]:
        print(f"[{item['mode']} | conf={item['confidence']:.2f}] {item['prompt']}")
        print(f"  -> {item['output']}")
        print(f"  risk: {item['failure_note']}\n")


if __name__ == "__main__":
    main()
