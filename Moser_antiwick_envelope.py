"""
Author: Justin Ronald Moser
Organization: Moser Building & Carpentry LLC (Saline, Michigan)
Attribution: Moser.a.i.builds | Framework: 5D-VOYNICH-FSM-ROOT-V1
Repository: voynichmanuscript/5d-topological-commons
Module: moser_antiwick_envelope.py
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path

MAX_ROOF_CLEARANCE_IN = 0.5


@dataclass
class AssemblySpec:
    tier: str
    posts: int
    pier_unit_cost: float
    base_unit_cost: float
    uhmw_pad_cost: float
    trim_soffit_per_post: float
    hardware_grade: str
    capillary_breaks: list[str]
    roof_to_wall_detail: str


TIERS: dict[str, AssemblySpec] = {
    "good": AssemblySpec(
        tier="good",
        posts=4,
        pier_unit_cost=95.0,
        base_unit_cost=65.0,
        uhmw_pad_cost=12.0,
        trim_soffit_per_post=260.0,
        hardware_grade="HDG + EPDM sill gasket",
        capillary_breaks=["foamed-glass/washed gravel", "EPDM gasket", "drip edge"],
        roof_to_wall_detail="Hemmed drip edge + reglet counter-flashing (<= 0.5 in)",
    ),
    "better": AssemblySpec(
        tier="better",
        posts=4,
        pier_unit_cost=125.0,
        base_unit_cost=115.0,
        uhmw_pad_cost=25.0,
        trim_soffit_per_post=420.0,
        hardware_grade="HDG standoff + UHMW shim + PVC plinth",
        capillary_breaks=["foamed-glass gravel", "UHMW-PE foot", "shadowed PVC reveal"],
        roof_to_wall_detail="2-piece counter-flashing + rainscreen vent strip (<= 0.5 in)",
    ),
    "best": AssemblySpec(
        tier="best",
        posts=4,
        pier_unit_cost=135.0,
        base_unit_cost=165.0,
        uhmw_pad_cost=60.0,
        trim_soffit_per_post=620.0,
        hardware_grade="316 SS standoff + SS anchors + UHMW + cellular PVC",
        capillary_breaks=[
            "drained frost pier + gravel",
            "316 SS standoff",
            "UHMW-PE sacrificial plinth",
            "shadowed cellular PVC reveal",
            "PVC/aluminum soffit & flashing",
        ],
        roof_to_wall_detail="Soldered/hemmed reglet flashing + zero-hover trim (<= 0.5 in)",
    ),
}


def evaluate_envelope(tier: str, posts: int, roof_clearance_in: float) -> dict:
    if tier not in TIERS:
        raise ValueError(f"Unknown tier '{tier}'. Choose from: {', '.join(TIERS)}")
    if posts < 1:
        raise ValueError("posts must be >= 1")

    spec = TIERS[tier]
    piers_total = posts * spec.pier_unit_cost
    bases_total = posts * spec.base_unit_cost
    uhmw_total = posts * spec.uhmw_pad_cost
    trim_total = posts * spec.trim_soffit_per_post
    materials_subtotal = piers_total + bases_total + uhmw_total + trim_total

    roof_gate_pass = 0.0 <= roof_clearance_in <= MAX_ROOF_CLEARANCE_IN
    gates = {
        "base_capillary_break": True,
        "post_end_grain_isolated": tier in ("better", "best"),
        "salt_corrosion_mitigated": tier == "best",
        "roof_to_wall_hover_le_half_inch": roof_gate_pass,
    }

    # 5D proxy vector for phase_invariant_probe.py compatibility:
    # [moisture_risk, salt_corrosion_risk, wicking_bridges, clearance_delta_in, tier_code]
    tier_code = {"good": 1.0, "better": 2.0, "best": 3.0}[tier]
    coord_5d = [
        round(3.0 if tier == "good" else (1.5 if tier == "better" else 0.5), 2),
        round(3.0 if tier == "good" else (1.8 if tier == "better" else 0.4), 2),
        round(float(max(0, 4 - len(spec.capillary_breaks))), 2),
        round(max(0.0, roof_clearance_in - MAX_ROOF_CLEARANCE_IN), 3),
        tier_code,
    ]

    return {
        "attribution": "Justin Ronald Moser | Moser Building & Carpentry LLC | Moser.a.i.builds",
        "repo": "voynichmanuscript/5d-topological-commons",
        "tier": tier,
        "posts": posts,
        "hardware_grade": spec.hardware_grade,
        "roof_to_wall_detail": spec.roof_to_wall_detail,
        "roof_clearance_in": roof_clearance_in,
        "max_allowed_roof_clearance_in": MAX_ROOF_CLEARANCE_IN,
        "materials_estimate_usd": {
            "piers": round(piers_total, 2),
            "standoff_bases": round(bases_total, 2),
            "uhmw_pads": round(uhmw_total, 2),
            "trim_and_soffit": round(trim_total, 2),
            "total_materials_only": round(materials_subtotal, 2),
        },
        "inspection_gates": gates,
        "coord_5d": coord_5d,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate anti-wick porch envelope and roof-to-wall clearance.")
    parser.add_argument("--tier", default="best", choices=list(TIERS.keys()))
    parser.add_argument("--posts", type=int, default=4)
    parser.add_argument("--roof-clearance-in", type=float, default=0.5)
    parser.add_argument("--out", help="Optional JSON output path.")
    args = parser.parse_args()

    report = evaluate_envelope(args.tier, args.posts, args.roof_clearance_in)
    rendered = json.dumps(report, indent=2)
    print(rendered)

    if args.out:
        Path(args.out).write_text(rendered + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
