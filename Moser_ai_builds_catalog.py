#!/usr/bin/env python3
"""
moser_ai_builds_catalog.py
Bundled catalog and structural specification model for 20 single-family
home designs (5-8 person occupancy) engineered with wood-free, fire-resistant,
and locally fabricable build systems.

Author: Justin Ronald Moser
Organization: Moser Building & Carpentry LLC (Saline, Michigan)
Affiliation: Independent Systems Research
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
import json
from typing import Iterable, List, Optional


@dataclass(frozen=True)
class HomeBuildDesign:
    design_id: int
    name: str
    archetype: str
    region_or_site: str
    occupancy_min: int
    occupancy_max: int
    approx_sqft: int
    bedrooms_summary: str
    bathrooms_summary: str
    build_systems: List[str]
    geometry_notes: str
    layout_summary: str

    def supports_headcount(self, people: int) -> bool:
        return self.occupancy_min <= people <= self.occupancy_max

    def sqft_per_person_range(self) -> tuple[float, float]:
        return (
            round(self.approx_sqft / self.occupancy_max, 1),
            round(self.approx_sqft / self.occupancy_min, 1),
        )


BUILDS: List[HomeBuildDesign] = [
    HomeBuildDesign(
        design_id=1,
        name="The Ridgeback Monolith",
        archetype="Earth-Sheltered Polygonal Vault",
        region_or_site="Sloped / Engineered Berm Site",
        occupancy_min=6,
        occupancy_max=8,
        approx_sqft=2800,
        bedrooms_summary="4 Bed",
        bathrooms_summary="2.5 Bath",
        build_systems=[
            "Inward-battered (1-3 deg) polygonal stone masonry retaining walls",
            "Pneumatic cellular geopolymer barrel vault with 2-ft soil mantle",
            "Continuous waterproofing membrane + R-20 rigid polyiso",
        ],
        geometry_notes="1/16 in slip tolerances; phased cast-in-place vault sections.",
        layout_summary="Single-level spine; south glazed great room/kitchen/dining, 4 north earth-sheltered bedrooms, east mechanical/pantry/mudroom.",
    ),
    HomeBuildDesign(
        design_id=2,
        name="The Copper-Clad Bark Pavilion",
        archetype="Rectilinear Modular Block & Standing-Seam Roof",
        region_or_site="Flat or Gentle Lot",
        occupancy_min=5,
        occupancy_max=7,
        approx_sqft=2600,
        bedrooms_summary="3-4 Bed",
        bathrooms_summary="2.5 Bath",
        build_systems=[
            "7.625 in interlocking cellular TPMS/gyroid blocks (<65 lbs)",
            "6 ft x 2.5 ft biomimetic bark panels (3/4 in overbite drip edge, 1/16 in snap-fit)",
            "Standing-seam copper roof + wood-free composite trusses + PCM/vascular raceways",
        ],
        geometry_notes="Rectilinear frost-wall footings and straightforward gable/shed planes.",
        layout_summary="Split-wing rectangle; open kitchen/living under vaulted composite trusses, primary suite on one wing, 2-3 bedrooms + bunk room on other.",
    ),
    HomeBuildDesign(
        design_id=3,
        name="The Twin-Pin Vault House",
        archetype="Linked Elongated Rack-Pin Pipe-Frame Domes",
        region_or_site="Open / Windy Lot",
        occupancy_min=6,
        occupancy_max=8,
        approx_sqft=3000,
        bedrooms_summary="4 Bed",
        bathrooms_summary="3 Bath",
        build_systems=[
            "Slotted alloy/steel poles with 3-way and 5-way slip junctions and 2-pin racking stops",
            "Inside-out liner, high-density spray foam, steel lath, and sprayed geopolymer/masonry",
            "Central flat-roofed copper-flashed service spine",
        ],
        geometry_notes="Repeatable tube arc templates and loose-fit tolerances for fast dry-fit.",
        layout_summary="Dome A (great room, dining, loft nook), central service spine (kitchen, pantry, laundry, mechanicals), Dome B (4 wedge bedrooms + central bath).",
    ),
    HomeBuildDesign(
        design_id=4,
        name="The Stacked Wedge Courtyard",
        archetype="Two-Story Polygonal Masonry & Composite Truss U-Shape",
        region_or_site="Narrow or Windy Lot",
        occupancy_min=6,
        occupancy_max=8,
        approx_sqft=3100,
        bedrooms_summary="4-5 Bed",
        bathrooms_summary="3 Bath",
        build_systems=[
            "Inward-battered (2-3 deg) wedge-lock stone/ceramic-polymer ground walls",
            "CNC-machined wood-free composite floor joists and roof trusses",
            "Corten steel, metal-lath baffle, biochar, and clay-pebble downspout filtration",
        ],
        geometry_notes="Two-story U-shape shelters central courtyard from prevailing winds and reduces roof/foundation footprint.",
        layout_summary="Ground floor: living/dining/kitchen, mudroom, 1-2 bedrooms, 2-bay shop/garage; upper floor: 3 bedrooms, 2 baths, courtyard landing.",
    ),
    HomeBuildDesign(
        design_id=5,
        name="The Hub-and-Pod Compound",
        archetype="Central Great-Room Dome + Block Bedroom Wings + Radiant Shop",
        region_or_site="Acreage / Homestead",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3200,
        bedrooms_summary="4 Bed",
        bathrooms_summary="3 Bath + Shop",
        build_systems=[
            "36-40 ft central bubble dome (rack-pin pipe-frame or pneumatic geopolymer)",
            "7.625 in cellular block bedroom pods with copper-flashed expansion collars",
            "Hydronic radiant slab loops + unencrypted battery storage",
        ],
        geometry_notes="High build phasing: central dome + Pod 1 first, followed by Pods 2 and 3.",
        layout_summary="Central gathering dome, Pod 1 primary suite, Pod 2 3 bedrooms + bath, Pod 3 mudroom/utility core + 2-3 bay radiant shop.",
    ),
    HomeBuildDesign(
        design_id=6,
        name="The Bio-Vault Monolith",
        archetype="Earth-Sheltered Polygonal & Cellular Geopolymer Ribbed Vault",
        region_or_site="South-Facing Hillside",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=2800,
        bedrooms_summary="4-5 Bed",
        bathrooms_summary="2.5 Bath",
        build_systems=[
            "3 deg inward-battered polygonal stone masonry bases",
            "Exposed cellular geopolymer arched ribs supporting a living earthen roof",
            "Biomimetic bark panels on vertical bulkheads + standing-seam copper rib caps",
        ],
        geometry_notes="Linear-curving bermed spine with repeatable arched rib formwork.",
        layout_summary="Single-level extended plan; central living/dining/kitchen under main vault, 4-5 earth-buffered bedrooms, walkout terrace.",
    ),
    HomeBuildDesign(
        design_id=7,
        name="The Tri-Pod Rack-Pin Pavilion",
        archetype="Three Linked Rack-Pin Geopolymer Domes with Central Spanning Core",
        region_or_site="Wooded / Open Homestead",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=2900,
        bedrooms_summary="4 Bed",
        bathrooms_summary="2.5-3 Bath",
        build_systems=[
            "Three 2-pin rack-pin alloy pipe domes sprayed inside-out with cellular geopolymer",
            "Interlocking biomimetic bark shingle cladding + inward-battered stone bases",
            "Copper-capped pentagonal skylight lanterns and copper-clad corridor vaults",
        ],
        geometry_notes="Clustered radial domes eliminate flat wind-loaded walls.",
        layout_summary="Center communal great room/kitchen/loft nook, left primary suite + study, right 3 wedge bedrooms + shared bath, linking utility spines.",
    ),
    HomeBuildDesign(
        design_id=8,
        name="The Interlocking Gyroid-Block Cascade",
        archetype="Stepped TPMS Cellular Block & Stone Cantilever Home",
        region_or_site="Stepped Hillside",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3100,
        bedrooms_summary="4-5 Bed",
        bathrooms_summary="3 Bath",
        build_systems=[
            "7.625 in interlocking cellular TPMS (gyroid) geopolymer bearing blocks",
            "Inward-battered polygonal stone base + biomimetic bark upper accents",
            "Standing-seam copper shed roofs configured for solar and rainwater harvesting",
        ],
        geometry_notes="Orthogonal geometric stacking with staggered terraces.",
        layout_summary="2.5 levels: lower mudroom/den/workshop/2 bedrooms, main great room/kitchen/pantry/terrace, upper primary + 2 bedrooms + laundry.",
    ),
    HomeBuildDesign(
        design_id=9,
        name="The Helix-Spine Dual Dome Compound",
        archetype="Twin Geopolymer Domes with High-Ceiling Central Butterfly Spine",
        region_or_site="Open / Courtyard Lot",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3000,
        bedrooms_summary="4-5 Bed",
        bathrooms_summary="3 Bath",
        build_systems=[
            "Two elongated 2-pin rack-pin geopolymer domes clad in biomimetic bark panels",
            "Inward-battered polygonal stone skirt walls + composite trusses",
            "Faceted standing-seam copper butterfly roof with triangular clerestories",
        ],
        geometry_notes="Repeatable circular-segment domes linked by straight-line faceted butterfly trusses.",
        layout_summary="Central kitchen/dining/hearth atrium, left 3 bedrooms + bath + loft, right primary suite + multi-bunk room + mechanical room.",
    ),
    HomeBuildDesign(
        design_id=10,
        name="The Wedge-Ring Courtyard Vessel",
        archetype="Inward-Battered Polygonal Ring with Vaulted Geopolymer Bays",
        region_or_site="Exposed / Windy Ridge",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3200,
        bedrooms_summary="4-5 Bed",
        bathrooms_summary="3.5 Bath",
        build_systems=[
            "3 deg inward-battered polygonal wedge-lock stone masonry lower ring",
            "Upper vaulted cellular geopolymer bays clad in biomimetic bark panels",
            "Tiered standing-seam copper roofs + dry-stack stone courtyard retaining walls",
        ],
        geometry_notes="Crescent/wedge geometry deflects external wind and shelters a central stone courtyard.",
        layout_summary="2 stories: ground mudroom/kitchen/dining/courtyard great room/1-2 bedrooms; upper 3-4 wedge bedrooms, baths, and library landing.",
    ),
    HomeBuildDesign(
        design_id=11,
        name="The Star-Spun Polygonal Cloister",
        archetype="Faceted Radial Pavilions with Central Lantern Tower",
        region_or_site="Wooded / Rolling Parcel",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3300,
        bedrooms_summary="4-5 Bed",
        bathrooms_summary="3 Bath",
        build_systems=[
            "3 deg inward-battered polygonal stone base + cream-tan cellular geopolymer upper blocks",
            "Biomimetic bark panels on recessed friezes + copper-framed octagonal lantern",
            "Multi-faceted standing-seam copper roofs with custom copper gutters/downspouts",
        ],
        geometry_notes="Predictable 120 deg and 135 deg masonry corners with single/double-pitch wings.",
        layout_summary="Two-level radial plan with central sunken hearth under lantern, 1 ground suite, 3 upper bedrooms including primary with balconies.",
    ),
    HomeBuildDesign(
        design_id=12,
        name="The Vaulted Gable Crest",
        archetype="Asymmetrical Gabled Spine with Cascading Segmental Vaults",
        region_or_site="Rolling Hill / Wooded Lot",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3200,
        bedrooms_summary="5 Bed",
        bathrooms_summary="3.5 Bath",
        build_systems=[
            "Inward-battered polygonal stone base and exterior fireplace chimney",
            "Repeating cellular geopolymer segmental barrel vaults with copper caps",
            "Decorative interlocking geopolymer block mid-band + biomimetic bark accents",
        ],
        geometry_notes="Identical repeatable curved vault formwork stepping down beside a rectilinear gabled spine.",
        layout_summary="Continuous central gathering/dining/kitchen spine, bedroom wings in stepped vaulted bays, upper loft bunkhouse and primary suite.",
    ),
    HomeBuildDesign(
        design_id=13,
        name="The Terraced Crescent Lantern",
        archetype="Angled Shed Modules with Sculptural Copper Light Monitors",
        region_or_site="Stepped / Sunlit Slope",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3100,
        bedrooms_summary="4 Bed + Loft",
        bathrooms_summary="2.5 Bath",
        build_systems=[
            "Inward-battered polygonal stone terraces/retaining walls + interlocking geopolymer blocks",
            "Biomimetic bark siding accents + standing-seam copper shed roofs",
            "Faceted copper-and-glass clerestory light monitors",
        ],
        geometry_notes="Flat-planed single-pitch shed roofs on angled non-curved linear walls.",
        layout_summary="Multi-level stepped plan with lower common room, walk-out stone terrace, chef's kitchen, 4 bedrooms, loft, and outdoor oven terrace.",
    ),
    HomeBuildDesign(
        design_id=14,
        name="The Trifolium Canopy Dome",
        archetype="Three Segmented Vault Wings with Central Faceted Butterfly Atrium",
        region_or_site="Forested / Meadow Lot",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3000,
        bedrooms_summary="4 Bed",
        bathrooms_summary="3 Bath",
        build_systems=[
            "Curved inward-battered polygonal stone skirt walls",
            "Segmented geopolymer domes (2-pin rack-pin or pneumatic) with biomimetic bark shingles",
            "Arched copper portals + copper standing-seam faceted butterfly atrium canopy",
        ],
        geometry_notes="Three circular-segment dome wings joined by straight-line triangular/composite trusses.",
        layout_summary="Central atrium living-dining-kitchen core with hearth; Wing A primary + study, Wing B 3 bedrooms + bath, Wing C mudroom/utility/studio.",
    ),
    HomeBuildDesign(
        design_id=15,
        name="The Zigzag Monolith & Sky-Court",
        archetype="Angular Interlocking Volumetric Courtyard Home",
        region_or_site="Open / Hillside Site",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3400,
        bedrooms_summary="5 Bed",
        bathrooms_summary="3.5 Bath",
        build_systems=[
            "Inward-battered polygonal stone lower level and outdoor hearth chimney",
            "Interlocking modular geopolymer upper blocks + biomimetic bark window surrounds",
            "Deep standing-seam copper roofs with angled clerestory monitors",
        ],
        geometry_notes="Built from rectilinear and 45/135 deg volumes on standard stepped frost footings.",
        layout_summary="Double-height great room and glass gallery, walk-out lower level with mudroom and 2 bedrooms, main master suite, upper 2 bedrooms + bunk loft.",
    ),
    HomeBuildDesign(
        design_id=16,
        name="The Arkona Road Modern-Farmhouse 2.0",
        archetype="Steeply Gabled Cellular Block Estate",
        region_or_site="Arkona Road · Saline, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3400,
        bedrooms_summary="4 Bed + Walkout",
        bathrooms_summary="3.5 Bath",
        build_systems=[
            "7.625 in interlocking cellular TPMS geopolymer blocks in cream limestone finish",
            "3 deg inward-battered polygonal fieldstone foundation piers",
            "Standing-seam metal/copper roofing + black-trimmed oversized windows + stone chimney",
        ],
        geometry_notes="Rectilinear frost-wall footings, twin-gable ridge line, and linked 3-car side-load garage.",
        layout_summary="Open great room, oversized kitchen island, walk-in pantry, snow-boot mudroom breezeway, main primary suite, 3 upper bedrooms, full walkout.",
    ),
    HomeBuildDesign(
        design_id=17,
        name="The Pleasant Lake Transitional Wedge",
        archetype="Transitional Luxury Terraced Wedge Estate",
        region_or_site="Pleasant Lake · Saline, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3600,
        bedrooms_summary="5 Bed",
        bathrooms_summary="3.5 Bath",
        build_systems=[
            "2.5 deg inward-battered wedge-lock fieldstone lower level and tiered patios",
            "Biomimetic bark siding panels (3/4 in overbite drip edge) + Corten/biochar downspout filters",
            "Matte-black standing-seam copper roofing + angled copper-and-glass light monitors",
        ],
        geometry_notes="Stepped rectangular bays with subtle 15 deg wing pivot for lakeside grade.",
        layout_summary="Double-height foyer, chef's kitchen, stone terrace with fire feature, main study/sunroom, 4 upper bedrooms with dual baths.",
    ),
    HomeBuildDesign(
        design_id=18,
        name="The 4 Corners Copper-Tudor Revival",
        archetype="Contemporary Copper-Tudor Revival",
        region_or_site="Four Corners · Saline, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3200,
        bedrooms_summary="4 Bed",
        bathrooms_summary="3 Bath",
        build_systems=[
            "Wood-free geopolymer-infilled composite structural ribs in biomimetic bark facade",
            "Inward-battered polygonal stone masonry base + stone chimney",
            "Standing-seam copper roofs, custom copper dormers, and octagonal lantern tower",
        ],
        geometry_notes="Rectangular footprint with intersecting steep-pitch gables engineered for snow shedding.",
        layout_summary="Breakfast-bar island kitchen, formal dining/music room, walk-in mudroom off side-entry garage, 4 upstairs bedrooms with walk-in closets.",
    ),
    HomeBuildDesign(
        design_id=19,
        name="The Saline River Organic Linear",
        archetype="Organic Linear Stone & Clerestory Sanctuary",
        region_or_site="Saline River · Saline, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3500,
        bedrooms_summary="4-5 Bed + Walkout",
        bathrooms_summary="3.5 Bath",
        build_systems=[
            "7.625 in TPMS cellular block spine with PCM thermal buffering and vascular raceways",
            "Inward-battered polygonal sandstone lower level + biomimetic bark/stone accents",
            "Single-pitch standing-seam copper shed roofs + clerestory light scoops + glass sliders",
        ],
        geometry_notes="Clean horizontal single-pitch shed planes stepping across a walkout river bluff.",
        layout_summary="Split-wing plan: primary wing, central great room/kitchen/sliders to stone patio, 3-bed kids' wing plus walkout flex suite.",
    ),
    HomeBuildDesign(
        design_id=20,
        name="The Washtenaw Vaulted Carriage House",
        archetype="Vaulted Carriage Estate & Prow Great Room",
        region_or_site="Lodi Township · Saline, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        approx_sqft=3800,
        bedrooms_summary="5 Bed + Loft",
        bathrooms_summary="4 Bath",
        build_systems=[
            "Interlocking cellular blocks + inward-battered fieldstone masonry + biomimetic bark accents",
            "Rack-pin alloy structural ribs under a segmental geopolymer barrel-vault great room",
            "Standing-seam copper/metal roofs, octagonal lantern cupola, and two-story prow glass",
        ],
        geometry_notes="Straight bedroom and 3-car carriage wings built alongside a repeatable curved vault bay.",
        layout_summary="Vaulted hearth great room, large center-island kitchen, mudroom-garage breezeway, 2 ground suites, 3 upper bedrooms plus vault loft.",
    ),
]


def validate_catalog(designs: Iterable[HomeBuildDesign]) -> List[str]:
    issues: List[str] = []
    seen_ids = set()
    for d in designs:
        if d.design_id in seen_ids:
            issues.append(f"Duplicate design_id: {d.design_id}")
        seen_ids.add(d.design_id)
        if not (5 <= d.occupancy_min <= d.occupancy_max <= 8):
            issues.append(
                f"Design {d.design_id} ({d.name}) outside 5-8 occupancy target: "
                f"{d.occupancy_min}-{d.occupancy_max}"
            )
        if d.approx_sqft < 2000:
            issues.append(f"Design {d.design_id} ({d.name}) unusually small: {d.approx_sqft} sq ft")
        if not d.build_systems:
            issues.append(f"Design {d.design_id} ({d.name}) has no build_systems listed")
    return issues


def filter_by_headcount(designs: Iterable[HomeBuildDesign], people: int) -> List[HomeBuildDesign]:
    return [d for d in designs if d.supports_headcount(people)]


def export_json(designs: Iterable[HomeBuildDesign], filepath: str) -> None:
    payload = {
        "author": "Justin Ronald Moser",
        "organization": "Moser Building & Carpentry LLC",
        "location_focus": "Saline, Michigan / Midwest (5-8 person single-family homes)",
        "total_designs": len(list(BUILDS)),
        "designs": [asdict(d) for d in designs],
    }
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)


def export_markdown_table(designs: Iterable[HomeBuildDesign], filepath: str) -> None:
    lines = [
        "# Moser AI Builds — 5–8 Person Home Catalog",
        "",
        "**Author:** Justin Ronald Moser | **Organization:** Moser Building & Carpentry LLC",
        "",
        "| # | Design Name | Site / Region | Occupancy | Approx. Sq Ft | Beds / Baths |",
        "| :--- | :--- | :--- | :---: | :---: | :--- |",
    ]
    for d in designs:
        lines.append(
            f"| {d.design_id} | {d.name} | {d.region_or_site} | "
            f"{d.occupancy_min}-{d.occupancy_max} | {d.approx_sqft:,} | "
            f"{d.bedrooms_summary}, {d.bathrooms_summary} |"
        )
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def print_summary(designs: List[HomeBuildDesign]) -> None:
    avg_sqft = sum(d.approx_sqft for d in designs) / len(designs)
    min_sqft = min(d.approx_sqft for d in designs)
    max_sqft = max(d.approx_sqft for d in designs)
    print(f"Loaded {len(designs)} designs (5-8 person target).")
    print(f"Square footage range: {min_sqft:,} - {max_sqft:,} sq ft (avg: {avg_sqft:,.0f} sq ft)\n")
    for d in designs:
        low_pp, high_pp = d.sqft_per_person_range()
        print(
            f"[{d.design_id:02d}] {d.name} ({d.region_or_site}) | "
            f"{d.occupancy_min}-{d.occupancy_max} ppl | {d.approx_sqft:,} sq ft "
            f"({low_pp}-{high_pp} sq ft/person)"
        )


def main(export_files: Optional[bool] = False) -> None:
    issues = validate_catalog(BUILDS)
    if issues:
        raise ValueError("Catalog validation failed:\n" + "\n".join(issues))
    print_summary(BUILDS)
    if export_files:
        export_json(BUILDS, "moser_ai_builds_20_homes.json")
        export_markdown_table(BUILDS, "moser_ai_builds_20_homes.md")
        print("\nExported moser_ai_builds_20_homes.json and moser_ai_builds_20_homes.md")


if __name__ == "__main__":
    main(export_files=False)
