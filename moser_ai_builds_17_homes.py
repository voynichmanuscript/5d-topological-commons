#!/usr/bin/env python3
"""
moser_ai_builds_17_homes.py
Catalog, validator, and exporter for the 17 single-family home designs
(5-8 person capacity) generated for Moser.a.i.builds.

Author: Justin Ronald Moser
Organization: Moser Building & Carpentry LLC (Saline, Michigan)
Affiliation: Independent Systems Research
Repository: voynichmanuscript/5d-topological-commons
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
from typing import Iterable, List, Optional


@dataclass(frozen=True)
class HomeBuild:
    build_id: str
    set_name: str
    location: str
    occupancy_min: int
    occupancy_max: int
    roof_system: str
    geometry_summary: str
    core_systems: List[str]

    def supports_headcount(self, people: int) -> bool:
        return self.occupancy_min <= people <= self.occupancy_max


BUILDS_17: List[HomeBuild] = [
    # Set 1: Regional Suburban & Estate (4)
    HomeBuild(
        build_id="PLY-01",
        set_name="regional",
        location="Downtown Plymouth, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="copper",
        geometry_summary="Steeply pitched copper-and-bark gables over cream cellular blocks and battered porch piers.",
        core_systems=["inward-battered stone", "7.625 in cellular TPMS blocks", "biomimetic bark", "copper roof"],
    ),
    HomeBuild(
        build_id="NOV-02",
        set_name="regional",
        location="North Novi, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="copper",
        geometry_summary="Low-slung shed residence with copper clerestory monitors, glass sliders, and stepped stone terrace.",
        core_systems=["inward-battered stone", "cellular blocks", "copper clerestories"],
    ),
    HomeBuild(
        build_id="NOV-03",
        set_name="regional",
        location="South Novi, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="matte-black metal",
        geometry_summary="Symmetrical executive gable-and-dormer massing with stone foundation piers.",
        core_systems=["matte-black metal roof", "cellular blocks", "stone piers"],
    ),
    HomeBuild(
        build_id="DEB-04",
        set_name="regional",
        location="Dearborn, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="copper",
        geometry_summary="Courtyard-framing stone and cellular-block home with copper hip/shed roofs and bark accents.",
        core_systems=["inward-battered stone", "cellular blocks", "biomimetic bark", "copper roof"],
    ),
    # Set 2: Sprawling Ann Arbor — Sharp Black Metal (4)
    HomeBuild(
        build_id="AA-05",
        set_name="ann_arbor_black_metal",
        location="Huron River, Ann Arbor, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="black standing-seam",
        geometry_summary="Stepped hillside wings with razor-sharp black standing-seam metal roofs and terraced fire patio.",
        core_systems=["sandstone retaining walls", "cellular geopolymer blocks", "biomimetic bark", "black standing-seam"],
    ),
    HomeBuild(
        build_id="AA-06",
        set_name="ann_arbor_black_metal",
        location="Burns Park, Ann Arbor, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="black standing-seam",
        geometry_summary="Long cantilevered black-metal eaves, limestone cellular walls, and brick/stone garden walks.",
        core_systems=["dry-stack stone piers", "limestone cellular walls", "black standing-seam"],
    ),
    HomeBuild(
        build_id="AA-07",
        set_name="ann_arbor_black_metal",
        location="Kerrytown, Ann Arbor, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="black standing-seam",
        geometry_summary="Horizontal courtyard layout with clerestory black-metal ridges, patterned blocks, and pergola.",
        core_systems=["inward-battered stone", "cellular TPMS blocks", "black standing-seam"],
    ),
    HomeBuild(
        build_id="AA-08",
        set_name="ann_arbor_black_metal",
        location="Old West Side, Ann Arbor, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="black standing-seam",
        geometry_summary="Multi-gable sprawling home with sharp black standing-seam roofs, twin chimneys, and deep porch.",
        core_systems=["inward-battered stone", "cellular geopolymer blocks", "black standing-seam"],
    ),
    # Set 3: Riverfront & Lakefront (4)
    HomeBuild(
        build_id="WAT-09",
        set_name="waterfront",
        location="Huron River Waterfront, Ann Arbor, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="black standing-seam",
        geometry_summary="Waterside linear wings with clerestory black metal roofs, curved fire terrace, and dock access.",
        core_systems=["battered cobble base", "cellular blocks", "black standing-seam"],
    ),
    HomeBuild(
        build_id="WAT-10",
        set_name="waterfront",
        location="Lakefront Cobble Shore, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="black standing-seam",
        geometry_summary="Multi-level stone-and-block waterfront home with outdoor kitchen/fire terraces and pier.",
        core_systems=["battered stone shoreline walls", "cellular blocks", "black standing-seam"],
    ),
    HomeBuild(
        build_id="WAT-11",
        set_name="waterfront",
        location="Bluff & River Bend, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="black standing-seam",
        geometry_summary="Steep-grade riverfront residence with cantilevered deck, stone stairs, and layered gables.",
        core_systems=["battered stone base", "biomimetic bark", "black standing-seam"],
    ),
    HomeBuild(
        build_id="WAT-12",
        set_name="waterfront",
        location="Whitmore Lake, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="black standing-seam",
        geometry_summary="Broad lakefront elevation with central clerestory dormer, curved patio wall, and dock.",
        core_systems=["battered stone walls", "cellular blocks", "black standing-seam"],
    ),
    # Set 4: Round & Glacial Moraine (5)
    HomeBuild(
        build_id="MOR-13",
        set_name="round_moraine",
        location="Glacial Moraine, Chelsea, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="copper",
        geometry_summary="Radial drum and copper lantern tower set into a boulder-strewn moraine slope.",
        core_systems=["inward-battered stone", "cellular TPMS blocks", "biomimetic bark", "copper roof"],
    ),
    HomeBuild(
        build_id="MOR-14",
        set_name="round_moraine",
        location="Waterloo Moraines, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="copper",
        geometry_summary="Circular pavilion with stepped copper clerestory crown, wrap-around glass, and fire terrace.",
        core_systems=["curved stone terrace", "cellular geopolymer", "copper roof"],
    ),
    HomeBuild(
        build_id="MOR-15",
        set_name="round_moraine",
        location="Irish Hills, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="copper",
        geometry_summary="Three linked circular dome pods connected by copper-clad vaults along a steep ridge.",
        core_systems=["battered stone base", "biomimetic bark", "copper vaults"],
    ),
    HomeBuild(
        build_id="MOR-16",
        set_name="round_moraine",
        location="Glacier Hills, Ann Arbor, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="copper",
        geometry_summary="Twin-turret curved courtyard residence with glass gallery, masonry hearth/oven, and stairs.",
        core_systems=["inward-battered stone", "cellular blocks", "copper dormers"],
    ),
    HomeBuild(
        build_id="MOR-17",
        set_name="round_moraine",
        location="Pinckney Moraine, Michigan",
        occupancy_min=5,
        occupancy_max=8,
        roof_system="copper",
        geometry_summary="Domed central rotunda with radiating circular wings and curved stone terraces.",
        core_systems=["inward-battered stone", "cellular blocks", "biomimetic bark", "copper dome"],
    ),
]


def validate_builds(builds: Iterable[HomeBuild]) -> List[str]:
    errors: List[str] = []
    seen_ids = set()
    for b in builds:
        if b.build_id in seen_ids:
            errors.append(f"Duplicate build_id: {b.build_id}")
        seen_ids.add(b.build_id)
        if not (5 <= b.occupancy_min <= b.occupancy_max <= 8):
            errors.append(f"{b.build_id}: occupancy outside 5-8 range")
        if not b.core_systems:
            errors.append(f"{b.build_id}: missing core_systems")
    return errors


def filter_builds(
    builds: Iterable[HomeBuild],
    set_name: Optional[str] = None,
    roof_system: Optional[str] = None,
    headcount: Optional[int] = None,
) -> List[HomeBuild]:
    result = list(builds)
    if set_name:
        result = [b for b in result if b.set_name == set_name]
    if roof_system:
        needle = roof_system.lower()
        result = [b for b in result if needle in b.roof_system.lower()]
    if headcount is not None:
        result = [b for b in result if b.supports_headcount(headcount)]
    return result


def export_json(builds: List[HomeBuild], out_path: Path) -> None:
    payload = {
        "author": "Justin Ronald Moser",
        "organization": "Moser Building & Carpentry LLC",
        "repository": "voynichmanuscript/5d-topological-commons",
        "count": len(builds),
        "builds": [asdict(b) for b in builds],
    }
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def export_markdown(builds: List[HomeBuild], out_path: Path) -> None:
    lines = [
        "# Moser.a.i.builds — 17-Home Catalog",
        "",
        "**Author:** Justin Ronald Moser | **Organization:** Moser Building & Carpentry LLC",
        "",
        "| ID | Set | Location | Occupancy | Roof | Summary |",
        "| :--- | :--- | :--- | :---: | :--- | :--- |",
    ]
    for b in builds:
        lines.append(
            f"| {b.build_id} | {b.set_name} | {b.location} | "
            f"{b.occupancy_min}-{b.occupancy_max} | {b.roof_system} | {b.geometry_summary} |"
        )
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Moser.a.i.builds 17-home catalog CLI")
    parser.add_argument("--set", dest="set_name", help="Filter by set_name")
    parser.add_argument("--roof", dest="roof_system", help="Filter by roof_system substring")
    parser.add_argument("--people", type=int, help="Filter by occupancy headcount (5-8)")
    parser.add_argument("--export-json", type=Path, help="Write JSON output to path")
    parser.add_argument("--export-md", type=Path, help="Write Markdown table output to path")
    return parser.parse_args()


def main() -> None:
    errors = validate_builds(BUILDS_17)
    if errors:
        raise ValueError("Catalog validation failed:\n" + "\n".join(errors))

    args = parse_args()
    filtered = filter_builds(
        BUILDS_17,
        set_name=args.set_name,
        roof_system=args.roof_system,
        headcount=args.people,
    )

    print(f"Showing {len(filtered)} of {len(BUILDS_17)} builds:")
    for b in filtered:
        print(
            f"{b.build_id} | {b.set_name:<21} | {b.location} | "
            f"{b.occupancy_min}-{b.occupancy_max} ppl | {b.roof_system}"
        )

    if args.export_json:
        export_json(filtered, args.export_json)
        print(f"Wrote JSON: {args.export_json}")
    if args.export_md:
        export_markdown(filtered, args.export_md)
        print(f"Wrote Markdown: {args.export_md}")


if __name__ == "__main__":
    main()
