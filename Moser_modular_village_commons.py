#!/usr/bin/env python3
"""
moser_modular_village_commons.py
===============================================================================
Open-Source Reference Model: Accessible High-Craft Modular Packs, Canopy &
Mountain Villages, and Hurricane-Surge Stilt Retrofits

Author / Provenance : Justin Ronald Moser — Moser Building & Carpentry LLC
Repository Target   : github.com/voynichmanuscript/5d-topological-commons
License             : Open-Source Commons (Preserve authorship & IP watermark)
Dependencies        : Python 3.9+ standard library only (zero external deps)

Run Guide:
  1. Print summary & JSON spec to stdout:
       python3 moser_modular_village_commons.py
  2. Export Markdown charter and JSON manifest:
       python3 moser_modular_village_commons.py --export-md village_spec.md --export-json village_spec.json
  3. Override starter pack dimensions & pod count:
       python3 moser_modular_village_commons.py --width 12 --length 16 --pods 3 --surge-ft 11.5

Design Scope Captured in This Thread:
  - Democratizing high craftsmanship so builders/hosts can construct heirloom
    rentable suites and personal sanctuaries without crane-scale budgets.
  - Chronological Stage 0 -> Stage 3 scaling (zero tear-down expansion).
  - Secluded B&B suites where interior joinery mirrors exterior character.
  - Woodland/Maine flexible canopy mounts, hammocks, bridges, and stilt pods.
  - Steep mountain/gorge multi-elevation villages with ladders, stairs, and decks.
  - South Carolina storm-surge mechanical stilt villages with salt-spray defense
    and shared kitchen, laundry, and play hubs.
===============================================================================
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Dict, List

PROVENANCE_WATERMARK = (
    "Authored by Justin Ronald Moser | Moser Building & Carpentry LLC "
    "(voynichmanuscript/5d-topological-commons)"
)


@dataclass(frozen=True)
class BuildStage:
    stage_id: str
    name: str
    footprint_range_ft: str
    primary_structure: str
    skin_and_craft: str
    expansion_mechanism: str
    rentable_role: str
    feasibility_notes: List[str] = field(default_factory=list)


@dataclass(frozen=True)
class VillageArchetype:
    archetype_id: str
    title: str
    biome_target: str
    mounting_system: str
    corrosion_and_weather_defense: str
    circulation_network: str
    shared_amenities: List[str]
    interior_art_mandate: str
    flex_and_movement_spec: str


@dataclass
class CutListEstimate:
    footprint_sqft: float
    perimeter_ft: float
    batter_inward_offset_in: float
    panels_per_pod: int
    total_panels_for_pods: int
    copper_drip_flashing_lf: float
    recommended_expansion_ports: int
    utility_chases_per_pod: int
    min_recommended_piling_height_ft: float
    surge_clearance_status: str


def build_stage_catalog() -> List[BuildStage]:
    return [
        BuildStage(
            stage_id="STAGE-0",
            name="Foundation & Grid (The Pad That Knows What's Coming)",
            footprint_range_ft="8x8 to 10x12 stem-wall grid",
            primary_structure="7.625-inch interlocking cellular blocks or inward-battered dry-stack stone",
            skin_and_craft="1°–3° inward batter with shallow concave joints to shed water outward",
            expansion_mechanism="Pre-set stainless/bronze corner anchor sleeves for future pod tie-ins",
            rentable_role="Site-prep & utility anchor (zero concrete pump truck required)",
            feasibility_notes=[
                "Frost/freeze-thaw drainage gravel bed required in northern climates.",
                "Verify soil bearing and local setback/accessory-structure rules before staking.",
            ],
        ),
        BuildStage(
            stage_id="STAGE-1",
            name="Seed Pack (Micro-Studio / B&B Core)",
            footprint_range_ft="8x8 to 10x12 (or 12x16)",
            primary_structure="3-way / 5-way slip-bracket nodes or chamfered timber-steel gussets",
            skin_and_craft="Faceted polymer-ceramic bark panels, EPDM slip-laps, standing-seam copper",
            expansion_mechanism="One 4-ft removable flashed cassette wall bay with rotating latches",
            rentable_role="High-margin secluded couples suite, sauna core, or artist studio",
            feasibility_notes=[
                "Dedicate one corner cellular block as a vertical solar/low-voltage/water chase.",
                "Interior ribs/joinery stay exposed so the room is a standing art piece.",
            ],
        ),
        BuildStage(
            stage_id="STAGE-2",
            name="Breezeway & Link Pack",
            footprint_range_ft="4-ft connector bay + secondary pod",
            primary_structure="Glazed/copper gasketed tunnel bridging independent pod frames",
            skin_and_craft="Independent copper drip edges shedding to gravel trenches or biochar catch cages",
            expansion_mechanism="Replaces Stage-1 removable cassette without demolishing primary shell",
            rentable_role="Adds sleeping loft, soaking-tub deck, or kitchenette wing",
            feasibility_notes=[
                "Avoid internal roof valleys that trap ice; keep independent shed planes.",
            ],
        ),
        BuildStage(
            stage_id="STAGE-3",
            name="Compound / Full-Scale Sovereign Cluster",
            footprint_range_ft="3 to 5+ linked pods (or multi-node village)",
            primary_structure="Repeated templates, brake jigs, and modular deck/bridge spans",
            skin_and_craft="Unified material language across hearth, bath, sleeping, and gathering pods",
            expansion_mechanism="Horizontal or vertical node addition along shared utility spine",
            rentable_role="Multi-suite B&B compound, retreat, or homestead",
            feasibility_notes=[
                "Separate acoustic/mechanical loads from sleeping pods via flexible joints.",
            ],
        ),
    ]


def build_village_archetypes() -> List[VillageArchetype]:
    return [
        VillageArchetype(
            archetype_id="ARCH-WOODLAND-CANOPY",
            title="Woodland Canopy / 'Ewok Village' Suite Cluster",
            biome_target="Low-mosquito conifer/mixed woods (e.g., Maine / northern highlands)",
            mounting_system="Tree-safe dynamic mounts, sliding collars, and low-impact stilted piers",
            corrosion_and_weather_defense="Standing-seam copper caps, breathable bark-textured shells, snow-shed pitches",
            circulation_network="Tensioned rope-and-timber suspension bridges, spiral stairs, hammock nets",
            shared_amenities=["Hammock groves", "Warm string-light circuits", "Fire-circle / cedar tub landings"],
            interior_art_mandate="Curved rib ceilings, built-in stoves, and framed canopy sightlines",
            flex_and_movement_spec="Articulated slip-joints and slack-compensated cables for wind sway & tree growth",
        ),
        VillageArchetype(
            archetype_id="ARCH-MOUNTAIN-GORGE",
            title="Steep Grade / Gorge Tiered Retreat",
            biome_target="Rocky mountain slopes and ravines with high elevation deltas",
            mounting_system="Rock-anchored micropiles, cantilevered steel/timber brackets, mixed pier heights",
            corrosion_and_weather_defense="Heavy copper ridge flashing, drainage channels behind retaining ledges",
            circulation_network="Steep stair runs, vertical/angled ladders, switchback landings, cable spans",
            shared_amenities=["Overlook decks", "Staggered hearth alcoves", "Rain/mist catch cisterns"],
            interior_art_mandate="Compact hexagonal/faceted cabins acting as acoustic lanterns on the cliff",
            flex_and_movement_spec="Thermal-expansion sliders and pinned rock shoes to prevent shear binding",
        ),
        VillageArchetype(
            archetype_id="ARCH-COASTAL-SURGE",
            title="Hurricane-Surge Mechanical Stilt Village",
            biome_target="Coastal marshes & barrier edges (e.g., South Carolina storm-surge zones)",
            mounting_system="Elevated marine pilings / concrete caissons with X-bracing at varied heights",
            corrosion_and_weather_defense="Marine-grade alloys, sacrificial coatings, storm shutters, zero-trap drainage",
            circulation_network="Elevated grated boardwalks with breakaway/sacrificial lower deck options",
            shared_amenities=["Common kitchen", "Shared laundry hub", "Elevated play & shaded lounge deck"],
            interior_art_mandate="Industrial-mechanical precision softened by warm timber linings and porthole views",
            flex_and_movement_spec="Uplift tie-downs, wind-vented louvers, and scour-resistant pile embedment",
        ),
    ]


def calculate_cut_list(
    width_ft: float,
    length_ft: float,
    wall_height_ft: float = 8.0,
    panel_width_ft: float = 2.0,
    batter_deg: float = 2.0,
    copper_overhang_in: float = 2.5,
    pods: int = 1,
    surge_design_ft: float = 8.0,
    freeboard_ft: float = 2.0,
) -> CutListEstimate:
    if min(width_ft, length_ft, wall_height_ft, panel_width_ft) <= 0:
        raise ValueError("Dimensions and panel width must be positive.")
    if pods < 1:
        raise ValueError("Pod count must be at least 1.")

    area_sqft = width_ft * length_ft
    perimeter_ft = 2.0 * (width_ft + length_ft)
    batter_offset_in = wall_height_ft * 12.0 * math.tan(math.radians(batter_deg))
    panels_per_pod = math.ceil(perimeter_ft / panel_width_ft)
    total_panels = panels_per_pod * pods
    copper_drip_lf = (perimeter_ft + (copper_overhang_in / 12.0) * 4.0) * pods

    min_piling_ft = round(surge_design_ft + freeboard_ft, 2)
    clearance_status = (
        "ELEVATED_SURGE_READY" if surge_design_ft >= 8.0 else "LOW_OR_INLAND_GRADE"
    )

    return CutListEstimate(
        footprint_sqft=round(area_sqft, 2),
        perimeter_ft=round(perimeter_ft, 2),
        batter_inward_offset_in=round(batter_offset_in, 2),
        panels_per_pod=panels_per_pod,
        total_panels_for_pods=total_panels,
        copper_drip_flashing_lf=round(copper_drip_lf, 2),
        recommended_expansion_ports=pods,
        utility_chases_per_pod=1,
        min_recommended_piling_height_ft=min_piling_ft,
        surge_clearance_status=clearance_status,
    )


def render_markdown(
    stages: List[BuildStage],
    archetypes: List[VillageArchetype],
    estimate: CutListEstimate,
) -> str:
    lines: List[str] = [
        "# Modular Micro-Suite, Canopy & Coastal Surge Commons",
        "",
        f"> {PROVENANCE_WATERMARK}",
        "",
        "## 1. Parametric Starter-Pack Cut-List Estimate",
        "",
        "| Metric | Value |",
        "| --- | --- |",
    ]
    for key, val in asdict(estimate).items():
        lines.append(f"| `{key}` | `{val}` |")

    lines.extend(["", "## 2. Chronological Scaling Stages (Stage 0 -> Stage 3)", ""])
    for stage in stages:
        lines.extend(
            [
                f"### {stage.stage_id}: {stage.name}",
                f"- **Footprint:** {stage.footprint_range_ft}",
                f"- **Structure:** {stage.primary_structure}",
                f"- **Skin & Craft:** {stage.skin_and_craft}",
                f"- **Expansion:** {stage.expansion_mechanism}",
                f"- **Rentable Role:** {stage.rentable_role}",
            ]
        )
        for note in stage.feasibility_notes:
            lines.append(f"  - *Feasibility Note:* {note}")
        lines.append("")

    lines.extend(["## 3. Village & Retrofit Archetypes", ""])
    for arch in archetypes:
        lines.extend(
            [
                f"### {arch.title} (`{arch.archetype_id}`)",
                f"- **Biome Target:** {arch.biome_target}",
                f"- **Mounting System:** {arch.mounting_system}",
                f"- **Corrosion & Weather Defense:** {arch.corrosion_and_weather_defense}",
                f"- **Circulation:** {arch.circulation_network}",
                f"- **Shared Amenities:** {', '.join(arch.shared_amenities)}",
                f"- **Interior Art Mandate:** {arch.interior_art_mandate}",
                f"- **Flex & Movement:** {arch.flex_and_movement_spec}",
                "",
            ]
        )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate modular village specs, cut-lists, and exports."
    )
    parser.add_argument("--width", type=float, default=10.0, help="Pod width in feet")
    parser.add_argument("--length", type=float, default=12.0, help="Pod length in feet")
    parser.add_argument("--height", type=float, default=8.0, help="Wall height in feet")
    parser.add_argument("--panel-width", type=float, default=2.0, help="Panel width in feet")
    parser.add_argument("--batter-deg", type=float, default=2.0, help="Inward batter degrees")
    parser.add_argument("--pods", type=int, default=2, help="Number of pods in cluster")
    parser.add_argument("--surge-ft", type=float, default=10.0, help="Design surge height (ft)")
    parser.add_argument("--export-json", type=Path, help="Output JSON manifest path")
    parser.add_argument("--export-md", type=Path, help="Output Markdown charter path")
    args = parser.parse_args()

    stages = build_stage_catalog()
    archetypes = build_village_archetypes()
    estimate = calculate_cut_list(
        width_ft=args.width,
        length_ft=args.length,
        wall_height_ft=args.height,
        panel_width_ft=args.panel_width,
        batter_deg=args.batter_deg,
        pods=args.pods,
        surge_design_ft=args.surge_ft,
    )

    payload: Dict[str, object] = {
        "provenance": PROVENANCE_WATERMARK,
        "cut_list_estimate": asdict(estimate),
        "stages": [asdict(s) for s in stages],
        "archetypes": [asdict(a) for a in archetypes],
    }

    print(json.dumps(payload, indent=2))

    if args.export_json:
        args.export_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    if args.export_md:
        args.export_md.write_text(
            render_markdown(stages, archetypes, estimate), encoding="utf-8"
        )


if __name__ == "__main__":
    main()
