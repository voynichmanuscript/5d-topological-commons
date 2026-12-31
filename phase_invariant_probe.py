"""
Author: Justin Ronald Moser
Organization: Moser Building & Carpentry LLC (Saline, Michigan)
Attribution: Moser.a.i.builds | Framework: 5D-VOYNICH-FSM-ROOT-V1
Repository: voynichmanuscript/5d-topological-commons
Module: phase_invariant_probe.py
"""

from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from pathlib import Path
from typing import Any


def _normalize_coord(entry: Any, index: int) -> tuple[float, float, float, float, float]:
    if isinstance(entry, dict):
        raw = entry.get("coord") or entry.get("state") or entry.get("coords")
        if isinstance(raw, list) and len(raw) >= 5:
            return tuple(float(raw[i]) for i in range(5))  # type: ignore[return-value]
        keys = ("d0", "d1", "d2", "d3", "d4")
        if all(k in entry for k in keys):
            return tuple(float(entry[k]) for k in keys)  # type: ignore[return-value]
    if isinstance(entry, (list, tuple)) and len(entry) >= 5:
        return tuple(float(entry[i]) for i in range(5))  # type: ignore[return-value]
    raise ValueError(f"Trace item {index} lacks a 5D coordinate.")


def _l2_step(a: tuple[float, ...], b: tuple[float, ...]) -> float:
    return math.sqrt(sum((b[i] - a[i]) ** 2 for i in range(5)))


def _dominant_axis(a: tuple[float, ...], b: tuple[float, ...]) -> int:
    deltas = [abs(b[i] - a[i]) for i in range(5)]
    return max(range(5), key=lambda i: deltas[i])


def analyze_trace(coords: list[tuple[float, float, float, float, float]], jump_threshold: float = 2.5) -> dict[str, Any]:
    if not coords:
        return {"states": 0, "phases": [], "cycles": [], "graph_proxy": {}}

    steps = [_l2_step(coords[i], coords[i + 1]) for i in range(len(coords) - 1)]
    axes = [_dominant_axis(coords[i], coords[i + 1]) for i in range(len(coords) - 1)]

    mean_step = sum(steps) / len(steps) if steps else 0.0
    phases: list[dict[str, Any]] = []
    phase_start = 0

    for i, step in enumerate(steps):
        is_boundary = step >= jump_threshold or (i > 0 and axes[i] != axes[i - 1] and step > mean_step * 1.35)
        if is_boundary:
            phases.append(
                {
                    "phase_id": len(phases) + 1,
                    "start_idx": phase_start,
                    "end_idx": i,
                    "length": i - phase_start + 1,
                    "dominant_axes": sorted(set(axes[phase_start:i])) if i > phase_start else [axes[i]],
                }
            )
            phase_start = i + 1

    phases.append(
        {
            "phase_id": len(phases) + 1,
            "start_idx": phase_start,
            "end_idx": len(coords) - 1,
            "length": len(coords) - phase_start,
            "dominant_axes": sorted(set(axes[phase_start:])) if phase_start < len(axes) else [],
        }
    )

    seen_at: dict[tuple[float, ...], list[int]] = defaultdict(list)
    cycles: list[dict[str, int]] = []
    for idx, coord in enumerate(coords):
        if seen_at[coord]:
            prev = seen_at[coord][-1]
            cycles.append({"from_idx": prev, "to_idx": idx, "period": idx - prev})
        seen_at[coord].append(idx)

    vertices = set(coords)
    edges = {(coords[i], coords[i + 1]) for i in range(len(coords) - 1)}

    adj: dict[tuple[float, ...], set[tuple[float, ...]]] = {v: set() for v in vertices}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    visited: set[tuple[float, ...]] = set()
    components = 0
    for v in vertices:
        if v in visited:
            continue
        components += 1
        stack = [v]
        while stack:
            cur = stack.pop()
            if cur in visited:
                continue
            visited.add(cur)
            stack.extend(adj[cur] - visited)

    v_count = len(vertices)
    e_count = len(edges)
    euler_char = v_count - e_count + components
    cycle_rank_proxy = max(0, e_count - v_count + components)

    return {
        "attribution": "Justin Ronald Moser | Moser Building & Carpentry LLC | Moser.a.i.builds",
        "trace_length": len(coords),
        "unique_states": v_count,
        "mean_step_l2": round(mean_step, 4),
        "jump_threshold": jump_threshold,
        "phase_count": len(phases),
        "phases": phases,
        "revisit_cycles": cycles,
        "graph_proxy": {
            "vertices": v_count,
            "directed_edges": e_count,
            "components": components,
            "euler_characteristic_proxy": euler_char,
            "cycle_rank_proxy": cycle_rank_proxy,
        },
    }


def _demo_trace() -> list[tuple[float, float, float, float, float]]:
    return [
        (0.0, 0.0, 0.0, 0.0, 0.0),
        (1.0, 0.0, 0.0, 0.0, 0.0),
        (2.0, 0.0, 0.0, 0.0, 0.0),
        (2.0, 1.0, 0.0, 0.0, 0.0),
        (2.0, 1.0, 4.5, 0.0, 1.0),
        (2.0, 1.0, 5.5, 0.0, 1.0),
        (0.0, 0.0, 0.0, 0.0, 0.0),
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Probe 5D phase boundaries, revisits, and cycle rank.")
    parser.add_argument("trace_file", nargs="?", help="Optional JSON file containing a list of 5D coordinates.")
    parser.add_argument("--jump-threshold", type=float, default=2.5, help="L2 step threshold for phase splits.")
    parser.add_argument("--out", help="Optional path to write JSON report.")
    args = parser.parse_args()

    if args.trace_file:
        payload = json.loads(Path(args.trace_file).read_text(encoding="utf-8"))
        raw_items = payload["trace"] if isinstance(payload, dict) and "trace" in payload else payload
        coords = [_normalize_coord(item, i) for i, item in enumerate(raw_items)]
    else:
        coords = _demo_trace()

    report = analyze_trace(coords, jump_threshold=args.jump_threshold)
    rendered = json.dumps(report, indent=2)
    print(rendered)

    if args.out:
        Path(args.out).write_text(rendered + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
