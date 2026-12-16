#!/usr/bin/env python3
"""
===============================================================================
AUTHORSHIP WATERMARK & PROVENANCE
Author:       Justin Ronald Moser
Organization: Moser Building & Carpentry LLC (Saline, Michigan)
Affiliation:  Independent Systems Research
Repository:   voynichmanuscript/5d-topological-commons
Script:       moser_new_ideas_architecture.py
Dependencies: Python 3.9+ standard library only (zero third-party packages)
===============================================================================

Full-detail engineering and systems toolkit for Moser Builds -> Genesis Monolith
and fluid economic pipelines:
1. 2-to-5 way multi-port junction hubs with custom pitch/yaw offset angles and
   inter-port clearance verification.
2. Tube Segment Arc Sheets & Arc-Match Mat tolerance checks ("bend it a little"
   character allowance + springback compensation).
3. Character-slot & two-pin rack-pin piecewise float-to-hard-stop kinematics and
   double-shear pin stress safety verification.
4. Multi-layer enclosure thermal resistance, two-pass light spray-foam
   exothermic lift limits, TPMS/cellular scaling, and Genesis Monolith volume
   roll-ups (15-kit starter pack: 5 true spheres, 5 elongated, 5 irregular).
5. Passive downspout/waterway filtration (Corten cage, metal-lath baffles,
   biochar, clay pebbles) & decentralized solar/battery/mesh node sizing.
6. Fluid economic pipeline flow & milestone-based builder payout/equity model.
7. Facebook-safe plain-text post generator (no raw LaTeX or wide tables).
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Sequence, Tuple


Vec3 = Tuple[float, float, float]


@dataclass
class PortSpec:
    port_id: int
    active: bool
    theta_deg: float
    phi_deg: float
    delta_theta_deg: float = 0.0
    delta_phi_deg: float = 0.0


@dataclass
class ArcSheetSpec:
    segment_id: str
    bend_radius_mm: float
    bend_angle_deg: float
    springback_ratio: float = 0.05
    mat_tolerance_mm: float = 6.0
    measured_max_error_mm: float = 3.0


@dataclass
class RackPinSpec:
    joint_id: str
    slot_length_mm: float
    pin_diameter_mm: float
    end_clearance_mm: float = 4.0
    fudge_mm: float = 6.0
    float_mm: float = 8.0
    extreme_load_n: float = 20000.0
    num_pins: int = 2
    shear_planes_per_pin: int = 2
    load_share_factor: float = 0.75
    pin_yield_mpa: float = 450.0
    safety_factor: float = 2.0


@dataclass
class EnclosureMonolithSpec:
    starter_spheres: int = 5
    starter_elongated: int = 5
    starter_irregular: int = 5
    sphere_vol_m3: float = 28.0
    elongated_vol_m3: float = 46.0
    irregular_vol_m3: float = 34.0
    monolith_vol_m3: float = 160.0
    tpms_volume_fraction: float = 0.28
    tpms_stiffness_exp: float = 1.7
    tpms_density_exp: float = 1.0
    foam_pass_thickness_mm: float = 25.0
    foam_temp_rise_per_25mm_c: float = 13.5
    max_safe_foam_rise_c: float = 25.0
    r_interior: float = 0.12
    r_exterior: float = 0.04
    layer_resistances_m2k_w: Tuple[Tuple[str, float], ...] = (
        ("outer_liner", 0.05),
        ("foam_pass_1", 1.15),
        ("foam_pass_2", 1.15),
        ("cement_lime_sand_or_berm", 1.85),
    )


@dataclass
class FieldUtilitySpec:
    catchment_area_m2: float = 45.0
    design_rainfall_mm_hr: float = 35.0
    biochar_void_fraction: float = 0.45
    clay_pebble_void_fraction: float = 0.38
    biochar_depth_m: float = 0.25
    clay_pebble_depth_m: float = 0.20
    solar_daily_wh: float = 2400.0
    battery_reserve_days: float = 3.0
    nominal_bus_v: float = 48.0


@dataclass
class PipelineStageSpec:
    stage_name: str
    inflow: float
    capacity: float
    friction_lambda: float
    local_value_add: float


def _dot(a: Vec3, b: Vec3) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _norm(a: Vec3) -> float:
    return math.sqrt(_dot(a, a))


def _normalize(a: Vec3) -> Vec3:
    n = _norm(a)
    if n <= 1e-15:
        raise ValueError("Cannot normalize near-zero vector.")
    return (a[0] / n, a[1] / n, a[2] / n)


def _rodrigues_rotate(v: Vec3, axis: Vec3, angle_rad: float) -> Vec3:
    k = _normalize(axis)
    cos_a = math.cos(angle_rad)
    sin_a = math.sin(angle_rad)
    dot_kv = _dot(k, v)
    cross_kv = (
        k[1] * v[2] - k[2] * v[1],
        k[2] * v[0] - k[0] * v[2],
        k[0] * v[1] - k[1] * v[0],
    )
    return (
        v[0] * cos_a + cross_kv[0] * sin_a + k[0] * dot_kv * (1.0 - cos_a),
        v[1] * cos_a + cross_kv[1] * sin_a + k[1] * dot_kv * (1.0 - cos_a),
        v[2] * cos_a + cross_kv[2] * sin_a + k[2] * dot_kv * (1.0 - cos_a),
    )


def spherical_unit(theta_deg: float, phi_deg: float) -> Vec3:
    th = math.radians(theta_deg)
    ph = math.radians(phi_deg)
    return _normalize((
        math.sin(th) * math.cos(ph),
        math.sin(th) * math.sin(ph),
        math.cos(th),
    ))


def compute_junction(hub_id: str, ports: Sequence[PortSpec], min_angle_deg: float = 20.0) -> Dict:
    active = [p for p in ports if p.active]
    if not (2 <= len(active) <= 5):
        raise ValueError(f"Hub {hub_id} requires 2 to 5 active ports; got {len(active)}.")

    vectors: List[Tuple[int, Vec3]] = []
    for p in active:
        u0 = spherical_unit(p.theta_deg, p.phi_deg)
        u_yaw = _rodrigues_rotate(u0, (0.0, 0.0, 1.0), math.radians(p.delta_phi_deg))
        phi_rad = math.radians(p.phi_deg + p.delta_phi_deg)
        tilt_axis = (-math.sin(phi_rad), math.cos(phi_rad), 0.0)
        if _norm(tilt_axis) < 1e-9:
            tilt_axis = (1.0, 0.0, 0.0)
        u_eff = _normalize(_rodrigues_rotate(u_yaw, tilt_axis, math.radians(p.delta_theta_deg)))
        vectors.append((p.port_id, u_eff))

    min_sep = 180.0
    clearances = []
    violations = []
    for i in range(len(vectors)):
        for j in range(i + 1, len(vectors)):
            id_a, va = vectors[i]
            id_b, vb = vectors[j]
            cos_val = max(-1.0, min(1.0, _dot(va, vb)))
            ang = math.degrees(math.acos(cos_val))
            min_sep = min(min_sep, ang)
            clearances.append({"pair": f"{id_a}-{id_b}", "angle_deg": round(ang, 2)})
            if ang < min_angle_deg:
                violations.append(f"Pair {id_a}-{id_b} at {ang:.2f} deg < {min_angle_deg:.2f} deg")

    return {
        "hub_id": hub_id,
        "port_mask": [1 if p.active else 0 for p in ports],
        "active_port_count": len(active),
        "min_pairwise_angle_deg": round(min_sep, 2),
        "min_required_angle_deg": min_angle_deg,
        "clearance_ok": len(violations) == 0,
        "violations": violations,
        "pairwise_angles": clearances,
        "effective_vectors": [
            {"port_id": pid, "u_eff": [round(x, 4) for x in vec]} for pid, vec in vectors
        ],
    }


def compute_arc_sheet(spec: ArcSheetSpec) -> Dict:
    if not (0.0 <= spec.springback_ratio < 1.0):
        raise ValueError("springback_ratio must be in [0.0, 1.0).")
    beta_rad = math.radians(spec.bend_angle_deg)
    l_arc = spec.bend_radius_mm * beta_rad
    l_chord = 2.0 * spec.bend_radius_mm * math.sin(beta_rad / 2.0)
    h_rise = spec.bend_radius_mm * (1.0 - math.cos(beta_rad / 2.0))
    beta_die = spec.bend_angle_deg / (1.0 - spec.springback_ratio)
    passes_mat = spec.measured_max_error_mm <= spec.mat_tolerance_mm

    return {
        "segment_id": spec.segment_id,
        "bend_radius_mm": spec.bend_radius_mm,
        "bend_angle_deg": spec.bend_angle_deg,
        "die_angle_deg": round(beta_die, 2),
        "arc_length_mm": round(l_arc, 2),
        "chord_length_mm": round(l_chord, 2),
        "mid_arc_rise_mm": round(h_rise, 2),
        "mat_tolerance_mm": spec.mat_tolerance_mm,
        "measured_max_error_mm": spec.measured_max_error_mm,
        "passes_arc_mat_character": passes_mat,
    }


def compute_rack_pin(spec: RackPinSpec) -> Dict:
    total_stroke = spec.slot_length_mm - spec.pin_diameter_mm - spec.end_clearance_mm
    lock_buffer = total_stroke - (spec.fudge_mm + spec.float_mm)
    area_one_pin = math.pi * (spec.pin_diameter_mm ** 2) / 4.0
    total_shear_area = spec.num_pins * spec.shear_planes_per_pin * area_one_pin
    tau_actual = (spec.extreme_load_n * spec.load_share_factor) / total_shear_area
    tau_allow = (spec.pin_yield_mpa / math.sqrt(3.0)) / spec.safety_factor

    return {
        "joint_id": spec.joint_id,
        "total_available_stroke_mm": round(total_stroke, 2),
        "fudge_mm": spec.fudge_mm,
        "float_mm": spec.float_mm,
        "hard_stop_onset_mm": round(spec.fudge_mm + spec.float_mm, 2),
        "pre_hard_stop_buffer_mm": round(lock_buffer, 2),
        "actual_shear_stress_mpa": round(tau_actual, 2),
        "allowable_shear_stress_mpa": round(tau_allow, 2),
        "kinematic_and_shear_ok": (lock_buffer >= 0.0) and (tau_actual <= tau_allow),
    }


def compute_enclosure_and_monolith(spec: EnclosureMonolithSpec) -> Dict:
    starter_kits = spec.starter_spheres + spec.starter_elongated + spec.starter_irregular
    starter_vol = (
        spec.starter_spheres * spec.sphere_vol_m3
        + spec.starter_elongated * spec.elongated_vol_m3
        + spec.starter_irregular * spec.irregular_vol_m3
    )
    total_vol = starter_vol + spec.monolith_vol_m3
    total_r_th = spec.r_interior + sum(r for _, r in spec.layer_resistances_m2k_w) + spec.r_exterior
    u_val = 1.0 / total_r_th if total_r_th > 0 else 0.0
    per_pass_rise = (spec.foam_pass_thickness_mm / 25.0) * spec.foam_temp_rise_per_25mm_c

    return {
        "starter_kits_total": starter_kits,
        "starter_breakdown": {
            "true_half_spheres": spec.starter_spheres,
            "elongated_half_spheres": spec.starter_elongated,
            "irregular_kits": spec.starter_irregular,
        },
        "starter_volume_m3": round(starter_vol, 2),
        "genesis_monolith_volume_m3": spec.monolith_vol_m3,
        "total_architecture_volume_m3": round(total_vol, 2),
        "total_thermal_resistance_m2k_w": round(total_r_th, 3),
        "u_value_w_m2k": round(u_val, 4),
        "two_pass_foam_total_mm": round(2.0 * spec.foam_pass_thickness_mm, 2),
        "per_pass_exothermic_rise_c": round(per_pass_rise, 2),
        "foam_pass_within_safe_limit": per_pass_rise <= spec.max_safe_foam_rise_c,
        "tpms_relative_stiffness": round(spec.tpms_volume_fraction ** spec.tpms_stiffness_exp, 4),
        "tpms_relative_density": round(spec.tpms_volume_fraction ** spec.tpms_density_exp, 4),
    }


def compute_field_utilities(spec: FieldUtilitySpec) -> Dict:
    # Peak runoff m3/s from catchment (m2) and rainfall (mm/hr -> m/s)
    rain_m_s = (spec.design_rainfall_mm_hr / 1000.0) / 3600.0
    peak_inflow_l_min = spec.catchment_area_m2 * rain_m_s * 1000.0 * 60.0
    pore_vol_m3_per_m2 = (
        spec.biochar_depth_m * spec.biochar_void_fraction
        + spec.clay_pebble_depth_m * spec.clay_pebble_void_fraction
    )
    bank_wh = spec.solar_daily_wh * spec.battery_reserve_days
    bank_ah = bank_wh / spec.nominal_bus_v

    return {
        "peak_runoff_l_per_min": round(peak_inflow_l_min, 2),
        "media_pore_volume_l_per_m2": round(pore_vol_m3_per_m2 * 1000.0, 2),
        "battery_bank_wh": round(bank_wh, 1),
        "battery_bank_ah_at_bus": round(bank_ah, 2),
    }


def compute_pipeline_and_milestones(
    stages: Sequence[PipelineStageSpec],
    weights: Sequence[float],
    qualities: Sequence[float],
    cash_pool_usd: float = 25000.0,
    equity_pool_shares: float = 100.0,
) -> Dict:
    if not math.isclose(sum(weights), 1.0, rel_tol=1e-6):
        raise ValueError("Milestone weights must sum to 1.0.")
    if len(weights) != len(qualities):
        raise ValueError("weights and qualities must have the same length.")

    flow_log = []
    flow = stages[0].inflow if stages else 0.0
    for st in stages:
        next_flow = min(st.capacity, max(0.0, (1.0 - st.friction_lambda) * flow + st.local_value_add))
        flow_log.append({
            "stage": st.stage_name,
            "inflow": round(flow, 2),
            "outflow": round(next_flow, 2),
            "friction_lambda": st.friction_lambda,
            "local_value_add": st.local_value_add,
        })
        flow = next_flow

    milestone_log = []
    total_cash = 0.0
    total_equity = 0.0
    for idx, (w, q) in enumerate(zip(weights, qualities), start=1):
        cash = cash_pool_usd * w * q
        eq = equity_pool_shares * w * q
        total_cash += cash
        total_equity += eq
        milestone_log.append({
            "milestone": idx,
            "weight": w,
            "quality": q,
            "cash_usd": round(cash, 2),
            "equity_shares": round(eq, 2),
        })

    return {
        "pipeline_stages": flow_log,
        "milestones": milestone_log,
        "total_cash_usd": round(total_cash, 2),
        "total_equity_shares": round(total_equity, 2),
    }


def format_facebook_post(report: Dict) -> str:
    arc = report["arc_sheet"]
    pin = report["rack_pin"]
    enc = report["enclosure_and_monolith"]
    util = report["field_utilities"]
    pipe = report["pipeline_and_milestones"]
    hub = report["junction"]

    lines = [
        "MOSER BUILDS -> GENESIS MONOLITH: NEW SYSTEM & PIPELINE NOTES",
        "",
        "From 15 starter kits (5 true half-spheres, 5 elongated half-spheres, 5 irregular kits) to multi-dome clusters and a Genesis Monolith anchor: 2-to-5 way hubs with custom offset angles, Arc-Match Mats, two-pin character slots, two-pass light foam + cement-lime-sand/berm shells, local water/power/mesh utilities, and milestone builder equity.",
        "",
        "HIGHLIGHTS",
        "- 2-to-5 Way Hubs + Custom Offsets: Active port masks and pitch/yaw offsets adapt to real terrain without abandoning common pole/pin hardware.",
        "- Arc Sheets & Arc-Match Mats: Bend on site to the mat template; slight variations are character, not scrap.",
        "- Two-Pin Character Slots: Controlled float under light wind/thermal shifts, locking into a hard stop under heavy loads.",
        "- Fluid Economic Pipelines: Local dome agriculture, decentralized power/mesh, and milestone payouts + equity for local and returning builders.",
        "",
        "SAMPLE MODEL OUTPUTS",
        f"- Junction {hub['hub_id']}: {hub['active_port_count']} active ports, min angle {hub['min_pairwise_angle_deg']} deg, ok={hub['clearance_ok']}",
        f"- Arc {arc['segment_id']}: L_arc={arc['arc_length_mm']} mm, L_chord={arc['chord_length_mm']} mm, rise={arc['mid_arc_rise_mm']} mm, die={arc['die_angle_deg']} deg",
        f"- Rack Pin {pin['joint_id']}: stroke={pin['total_available_stroke_mm']} mm, hard-stop={pin['hard_stop_onset_mm']} mm, tau={pin['actual_shear_stress_mpa']} MPa (limit {pin['allowable_shear_stress_mpa']} MPa)",
        f"- Volume & Thermal: {enc['total_architecture_volume_m3']} m3 combined vol, U={enc['u_value_w_m2k']} W/m2K, foam pass rise={enc['per_pass_exothermic_rise_c']} C",
        f"- Utilities & Milestones: {util['battery_bank_wh']} Wh reserve, ${pipe['total_cash_usd']} cash + {pipe['total_equity_shares']} equity shares earned",
        "",
        "Full code & watermarked scripts: github.com/voynichmanuscript/5d-topological-commons",
        "#MoserBuilds #GenesisMonolith #ModularArchitecture #BuilderEquity #OpenSource",
    ]
    return "\n".join(lines)


def run_demo() -> Dict:
    ports = [
        PortSpec(1, True, 55.0, 0.0, 2.0, 0.0),
        PortSpec(2, True, 55.0, 120.0, -1.5, 3.0),
        PortSpec(3, True, 55.0, 240.0, 1.5, -2.5),
        PortSpec(4, True, 25.0, 60.0, 2.5, 1.0),
        PortSpec(5, False, 90.0, 180.0, 0.0, 0.0),
    ]
    arc = ArcSheetSpec("ARC-S1-30DEG", bend_radius_mm=2400.0, bend_angle_deg=30.0, springback_ratio=0.06, mat_tolerance_mm=8.0, measured_max_error_mm=3.2)
    pin = RackPinSpec("PIN-NODE-04", slot_length_mm=44.0, pin_diameter_mm=12.0, fudge_mm=6.0, float_mm=8.0)
    enc = EnclosureMonolithSpec()
    util = FieldUtilitySpec()
    stages = [
        PipelineStageSpec("Local Hub & Arc Prep", 100.0, 125.0, 0.08, 15.0),
        PipelineStageSpec("Dome Ag & Micro-Grid", 110.0, 145.0, 0.05, 25.0),
        PipelineStageSpec("Regional Trade & Monolith Build", 130.0, 170.0, 0.04, 20.0),
    ]
    weights = [0.25, 0.35, 0.40]
    qualities = [1.0, 1.0, 0.95]

    return {
        "author": "Justin Ronald Moser",
        "organization": "Moser Building & Carpentry LLC",
        "junction": compute_junction("HUB-5CAP-4A", ports),
        "arc_sheet": compute_arc_sheet(arc),
        "rack_pin": compute_rack_pin(pin),
        "enclosure_and_monolith": compute_enclosure_and_monolith(enc),
        "field_utilities": compute_field_utilities(util),
        "pipeline_and_milestones": compute_pipeline_and_milestones(stages, weights, qualities),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Moser Builds -> Genesis Monolith model and export outputs.")
    parser.add_argument("--out-dir", type=Path, default=Path("moser_new_ideas_out"), help="Output directory")
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    report = run_demo()
    fb_text = format_facebook_post(report)

    json_file = args.out_dir / "moser_new_ideas_report.json"
    fb_file = args.out_dir / "facebook_post.txt"

    json_file.write_text(json.dumps(report, indent=2), encoding="utf-8")
    fb_file.write_text(fb_text, encoding="utf-8")

    print(f"Saved {json_file}")
    print(f"Saved {fb_file}\n")
    print(fb_text)


if __name__ == "__main__":
    main()
