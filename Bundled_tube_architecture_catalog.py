#!/usr/bin/env python3
"""
Authorship Watermark: Justin Ronald Moser | Moser Building & Carpentry LLC
Repository Target: voynichmanuscript/5d-topological-commons (Moser.a.i.builds)
Module: bundled_tube_architecture_catalog.py

Zero-dependency Python 3.10+ reference catalog and audit utility for:
  - Bundled-tube & sparse-lacing column concepts (8 ft interior to bridge piers)
  - Michigan climate material gating (cast epoxy indoor-only; PMMA/FEP slip accents)
  - Hospitality, restaurant, waterfront, topological tunnel, and Genesis Monolith offshoots
  - Solar-powered children's play set & night-time art schedule (play +1 hr after dark,
    accent lights active until 01:00 local time)
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any


AUTHOR_WATERMARK = "Justin Ronald Moser - Moser Building & Carpentry LLC"
SCHEMA_VERSION = "1.0.0"


@dataclass(frozen=True)
class MaterialRule:
    name: str
    category: str
    michigan_outdoor_allowed: bool
    structural_primary_allowed: bool
    notes: str


@dataclass(frozen=True)
class SolarPlaySchedule:
    play_window_after_sunset_hours: float = 1.0
    accent_lights_cutoff_hour_24: float = 1.0  # 01:00 AM next day
    target_autonomous_nights: int = 3
    panel_watts_per_node: float = 200.0
    battery_wh_per_node: float = 960.0
    active_play_watts: float = 65.0
    accent_art_watts: float = 18.0

    def estimated_runtime_hours(self, dusk_hour_24: float = 18.0) -> dict[str, float]:
        """Compute play-window and accent-art energy draw from dusk to 01:00."""
        play_hours = self.play_window_after_sunset_hours
        if self.accent_lights_cutoff_hour_24 >= dusk_hour_24:
            total_span = self.accent_lights_cutoff_hour_24 - dusk_hour_24
        else:
            total_span = (24.0 - dusk_hour_24) + self.accent_lights_cutoff_hour_24
        accent_only_hours = max(0.0, total_span - play_hours)
        nightly_wh = (play_hours * self.active_play_watts) + (
            accent_only_hours * self.accent_art_watts
        )
        usable_battery_wh = self.battery_wh_per_node * 0.80  # conservative DoD guard
        autonomy_nights = usable_battery_wh / nightly_wh if nightly_wh > 0 else 0.0
        return {
            "dusk_hour_24": dusk_hour_24,
            "total_night_span_hours": round(total_span, 2),
            "play_window_hours": round(play_hours, 2),
            "accent_only_hours": round(accent_only_hours, 2),
            "nightly_draw_wh": round(nightly_wh, 1),
            "usable_battery_wh": round(usable_battery_wh, 1),
            "estimated_autonomy_nights": round(autonomy_nights, 2),
        }


@dataclass(frozen=True)
class ColumnConcept:
    concept_id: str
    title: str
    scale_tier: str  # tier_1_interior | tier_2_pavilion | tier_3_bridge_monolith | play_art
    environment: str  # indoor | outdoor_michigan | covered_waterfront
    height_ft_range: tuple[float, float]
    pipe_specs_in: list[str]
    primary_materials: list[str]
    lacing_strategy: str
    suggested_collar_tiers: int
    lighting_approach: str
    uses_epoxy: bool
    notes: str = ""
    tags: list[str] = field(default_factory=list)


MATERIAL_RULES: dict[str, MaterialRule] = {
    "cast_epoxy": MaterialRule(
        name="Cast / Poured Epoxy",
        category="polymer_matrix",
        michigan_outdoor_allowed=False,
        structural_primary_allowed=False,
        notes="UV yellowing, freeze-thaw crazing, and thermal mismatch against steel outdoors.",
    ),
    "cast_acrylic_pmma": MaterialRule(
        name="Cast Acrylic (PMMA)",
        category="optical_sleeve",
        michigan_outdoor_allowed=True,
        structural_primary_allowed=False,
        notes="Use only as replaceable, slip-mounted light-pipe accents; never primary load.",
    ),
    "fluoropolymer_fep_pfa": MaterialRule(
        name="Fluoropolymer (FEP / PFA)",
        category="optical_sleeve",
        michigan_outdoor_allowed=True,
        structural_primary_allowed=False,
        notes="High UV/chemical resistance; specialty pricing for larger diameters.",
    ),
    "structural_steel_corten": MaterialRule(
        name="Structural Steel / Weathering (Corten) Pipe",
        category="primary_member",
        michigan_outdoor_allowed=True,
        structural_primary_allowed=True,
        notes="Primary axial/shear/seismic carrier; pair with drainage weeps and slip grommets.",
    ),
    "stainless_rod_armature": MaterialRule(
        name="Stainless Steel Tension Rods / Standoffs",
        category="lacing_hardware",
        michigan_outdoor_allowed=True,
        structural_primary_allowed=False,
        notes="Conceals inside or between spaced tubes to stabilize non-bearing interior bundles.",
    ),
    "powder_coated_steel_play": MaterialRule(
        name="Rounded Powder-Coated Steel Tube",
        category="play_structure",
        michigan_outdoor_allowed=True,
        structural_primary_allowed=True,
        notes="Smooth closed loops, non-entrapment spacing, soft rubberized fall surfacing.",
    ),
}


CONCEPTS: list[ColumnConcept] = [
    ColumnConcept(
        concept_id="BR-01-GRASS-SLIP",
        title="Wandering Grass-Blade Bridge Pier",
        scale_tier="tier_3_bridge_monolith",
        environment="outdoor_michigan",
        height_ft_range=(35.0, 75.0),
        pipe_specs_in=["6 in. OD heavy-wall", "8 in. OD heavy-wall", "12 in. OD structural"],
        primary_materials=["structural_steel_corten"],
        lacing_strategy="Bolted feed-through slip brackets & collar rings at buckling nodes",
        suggested_collar_tiers=4,
        lighting_approach="Serviceable base/cap grazing only; no exterior epoxy",
        uses_epoxy=False,
        notes="Organic crossing tubes with open sightlines and drainage weeps.",
        tags=["bridge", "slip-brackets", "michigan-safe"],
    ),
    ColumnConcept(
        concept_id="BR-02-ORGANIC-DIAGRID",
        title="Weight-Saving Organic Diagrid Pier",
        scale_tier="tier_3_bridge_monolith",
        environment="outdoor_michigan",
        height_ft_range=(45.0, 90.0),
        pipe_specs_in=["6 in. OD", "8 in. OD", "12 in. OD", "14 in. OD"],
        primary_materials=["structural_steel_corten"],
        lacing_strategy="Sparse trussed node intersections with shear-transfer collars",
        suggested_collar_tiers=5,
        lighting_approach="Optional slip-mounted PMMA accent away from salt spray",
        uses_epoxy=False,
        notes="Balances visual awe, mass reduction, and cyclic fatigue durability.",
        tags=["bridge", "diagrid", "weight-savings"],
    ),
    ColumnConcept(
        concept_id="BR-03-CANYON-MONOLITH",
        title="Tall Canyon / Genesis Monolith Pillar",
        scale_tier="tier_3_bridge_monolith",
        environment="outdoor_michigan",
        height_ft_range=(70.0, 140.0),
        pipe_specs_in=["8 in. OD", "12 in. OD", "16 in. OD"],
        primary_materials=["structural_steel_corten"],
        lacing_strategy="Staggered ring diaphragms + internal inspection access",
        suggested_collar_tiers=7,
        lighting_approach="Architectural uplighting from footing plinth",
        uses_epoxy=False,
        notes="Maximum vertical drama for mega-spans or Genesis Monolith supports.",
        tags=["monolith", "tall-pier", "genesis"],
    ),
    ColumnConcept(
        concept_id="IN-01-SPAGHETTI-EPOXY",
        title="1-Inch Clear Epoxy Spaghetti Interior Column",
        scale_tier="tier_1_interior",
        environment="indoor",
        height_ft_range=(8.0, 28.0),
        pipe_specs_in=["1 in. OD clear/lighted epoxy tubes"],
        primary_materials=["cast_epoxy", "stainless_rod_armature"],
        lacing_strategy="Hidden stainless rods + minimal spacer rings keeping tubes apart",
        suggested_collar_tiers=3,
        lighting_approach="End-lit / edge-lit LEDs with serviceable base/cap drivers",
        uses_epoxy=True,
        notes="Vacuum/pressure degassed pour for zero-bubble clarity indoors.",
        tags=["interior", "epoxy", "lighting"],
    ),
    ColumnConcept(
        concept_id="IN-02-HOTEL-CANOPY",
        title="Atrium Tree-Branch Column (Planned vs. Organic)",
        scale_tier="tier_2_pavilion",
        environment="indoor",
        height_ft_range=(24.0, 80.0),
        pipe_specs_in=["2 in. OD", "4 in. OD", "6 in. OD"],
        primary_materials=["structural_steel_corten", "cast_epoxy"],
        lacing_strategy="Sparse fork collars transitioning from trunk bundle to canopy",
        suggested_collar_tiers=4,
        lighting_approach="Warm internal/hybrid epoxy light channels",
        uses_epoxy=True,
        notes="Supports lobby ceilings or Genesis Monolith interior overhangs.",
        tags=["hotel", "atrium", "tree-branch"],
    ),
    ColumnConcept(
        concept_id="IN-03-RESTAURANT-TEXTURE",
        title="Restaurant Environmental Texture Column",
        scale_tier="tier_1_interior",
        environment="indoor",
        height_ft_range=(9.0, 18.0),
        pipe_specs_in=["1.5 in. OD", "3 in. OD", "4 in. OD"],
        primary_materials=["structural_steel_corten", "cast_epoxy"],
        lacing_strategy="Low-profile rings blending into ceiling rib extensions",
        suggested_collar_tiers=2,
        lighting_approach="Amber grazing + diffused epoxy ribs",
        uses_epoxy=True,
        notes="Adds acoustic/visual texture without blocking dining sightlines.",
        tags=["restaurant", "hospitality", "texture"],
    ),
    ColumnConcept(
        concept_id="WF-01-WATERFRONT-CANOPY",
        title="Covered Waterfront Branching Canopy",
        scale_tier="tier_2_pavilion",
        environment="covered_waterfront",
        height_ft_range=(16.0, 36.0),
        pipe_specs_in=["4 in. OD", "6 in. OD", "8 in. OD"],
        primary_materials=["structural_steel_corten", "cast_acrylic_pmma"],
        lacing_strategy="Bolted collar clusters with drip-edge isolation",
        suggested_collar_tiers=3,
        lighting_approach="Weather-sealed warm linear sleeves; no exposed epoxy",
        uses_epoxy=False,
        notes="Bridges porch/promenade shelter with glowing branch geometry.",
        tags=["waterfront", "canopy", "porch"],
    ),
    ColumnConcept(
        concept_id="IN-04-TOPO-TUNNEL",
        title="Multi-Colored Topological Mesh Tunnel",
        scale_tier="tier_1_interior",
        environment="indoor",
        height_ft_range=(10.0, 22.0),
        pipe_specs_in=["0.75 in. OD", "1.25 in. OD"],
        primary_materials=["cast_epoxy", "stainless_rod_armature"],
        lacing_strategy="Gather-junction hubs with tensioned stainless standoffs",
        suggested_collar_tiers=5,
        lighting_approach="Addressable multi-color optical runs",
        uses_epoxy=True,
        notes="Organic start/gather junctions for corridors, galleries, or lobbies.",
        tags=["topology", "tunnel", "multi-color"],
    ),
    ColumnConcept(
        concept_id="PL-01-SOLAR-PLAY-ART",
        title="Solar Night-Art Children's Play Set",
        scale_tier="play_art",
        environment="outdoor_michigan",
        height_ft_range=(4.0, 14.0),
        pipe_specs_in=["3 in. OD", "4 in. OD", "6 in. OD rounded"],
        primary_materials=["powder_coated_steel_play", "cast_acrylic_pmma"],
        lacing_strategy="Closed-loop non-entrapment arches & flush collars",
        suggested_collar_tiers=3,
        lighting_approach="100% solar: play lighting +1 hr after dark; accents to 01:00",
        uses_epoxy=False,
        notes="Enforces Michigan epoxy ban; prioritizes impact/fall safety.",
        tags=["playground", "solar", "night-art"],
    ),
]


def recommend_collar_spacing_ft(height_ft: float, collar_tiers: int) -> dict[str, float]:
    """Compute nominal unbraced span using sparse node distribution."""
    spans = max(1, collar_tiers - 1)
    avg_span = height_ft / spans
    # Effective length factor K proxy for sparse collared bundles
    k_factor = 0.85 if collar_tiers >= 4 else 1.0
    effective_unbraced_ft = avg_span * k_factor
    return {
        "height_ft": height_ft,
        "collar_tiers": float(collar_tiers),
        "nominal_span_ft": round(avg_span, 2),
        "effective_unbraced_ft": round(effective_unbraced_ft, 2),
    }


def audit_concepts() -> list[dict[str, Any]]:
    """Audit every concept against the Michigan outdoor-epoxy rule."""
    findings: list[dict[str, Any]] = []
    for c in CONCEPTS:
        violations: list[str] = []
        if c.environment == "outdoor_michigan" and c.uses_epoxy:
            violations.append("EPOXY_OUTSIDE_MICHIGAN: cast epoxy prohibited outdoors")
        for mat_key in c.primary_materials:
            rule = MATERIAL_RULES.get(mat_key)
            if rule and c.environment == "outdoor_michigan" and not rule.michigan_outdoor_allowed:
                violations.append(f"MATERIAL_MISMATCH: {rule.name} not allowed outdoors")
        mid_height = sum(c.height_ft_range) / 2.0
        spacing = recommend_collar_spacing_ft(mid_height, c.suggested_collar_tiers)
        findings.append(
            {
                "concept_id": c.concept_id,
                "title": c.title,
                "environment": c.environment,
                "status": "PASS" if not violations else "FAIL",
                "violations": violations,
                "spacing_check": spacing,
            }
        )
    return findings


def render_markdown_report(findings: list[dict[str, Any]], solar_stats: dict[str, float]) -> str:
    lines = [
        f"# Bundled-Tube Architecture & Solar Play-Art Report",
        f"**Watermark:** {AUTHOR_WATERMARK} | **Schema:** {SCHEMA_VERSION}",
        "",
        "## Audit Summary",
        "| ID | Concept | Environment | Status | Avg Unbraced Span (ft) |",
        "| :--- | :--- | :--- | :--- | ---: |",
    ]
    by_id = {c.concept_id: c for c in CONCEPTS}
    for item in findings:
        cid = item["concept_id"]
        title = by_id[cid].title
        span = item["spacing_check"]["effective_unbraced_ft"]
        lines.append(f"| {cid} | {title} | {item['environment']} | {item['status']} | {span:.2f} |")

    lines.extend(
        [
            "",
            "## Solar Play-Set Schedule (Dusk + 1h Play; Accents Until 01:00)",
            f"- Total night span modeled: **{solar_stats['total_night_span_hours']} h**",
            f"- Active play window: **{solar_stats['play_window_hours']} h**",
            f"- Accent-only art window: **{solar_stats['accent_only_hours']} h**",
            f"- Nightly draw per node: **{solar_stats['nightly_draw_wh']} Wh**",
            f"- Usable battery (80% DoD): **{solar_stats['usable_battery_wh']} Wh**",
            f"- Estimated autonomy: **{solar_stats['estimated_autonomy_nights']} nights**",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit and export bundled-tube concepts.")
    parser.add_argument("--json-out", type=Path, help="Optional path to write JSON report.")
    parser.add_argument("--md-out", type=Path, help="Optional path to write Markdown report.")
    parser.add_argument("--dusk-hour", type=float, default=18.0, help="24h dusk time (default 18.0).")
    args = parser.parse_args()

    findings = audit_concepts()
    schedule = SolarPlaySchedule()
    solar_stats = schedule.estimated_runtime_hours(dusk_hour_24=args.dusk_hour)
    md_report = render_markdown_report(findings, solar_stats)

    payload = {
        "watermark": AUTHOR_WATERMARK,
        "schema_version": SCHEMA_VERSION,
        "concepts": [asdict(c) for c in CONCEPTS],
        "material_rules": {k: asdict(v) for k, v in MATERIAL_RULES.items()},
        "audit_findings": findings,
        "solar_schedule": asdict(schedule),
        "solar_runtime_estimate": solar_stats,
    }

    if args.json_out:
        args.json_out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    if args.md_out:
        args.md_out.write_text(md_report, encoding="utf-8")

    print(md_report)
    if any(item["status"] != "PASS" for item in findings):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
