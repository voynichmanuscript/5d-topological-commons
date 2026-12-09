# ==============================================================================
# Author: Justin Ronald Moser | Moser Building & Carpentry LLC
# Repository: voynichmanuscript/5d-topological-commons
# Module: hl_tasn_applications_master.py
# License: Open-Source / Public-Domain Engineering Commons
# Dependencies: Python Standard Library Only (math, json, dataclasses, typing)
# ==============================================================================
"""
HL-TASN Variable-Compliance Multi-Application Master Model
---------------------------------------------------------
Evaluates graded Triply Periodic Minimal Surface (TPMS) hybrid Gyroid /
Schwarz-P sponge lattices with directional wall-thickness grading ("degrees of
squishiness") across 12 structural, thermal, acoustic, marine, mobility,
biomedical, and robotic applications.

Key Outputs per Application:
  - envelope_vol_L     : Total bounding/active envelope volume in liters
  - fill_fraction      : Solid lattice volume fraction (0.0 to 1.0)
  - solid_vol_L        : Solid material volume in liters
  - void_vol_L         : Open/internal void volume in liters
  - mass_kg            : Estimated component mass in kilograms
  - squish_index       : Normalized compliance / "squishiness" rating (0.0-1.0)
  - stiffness_ratio    : Relative stiff-to-compliant zone wall ratio
  - f0_resonant_hz     : Fundamental acoustic / tap-diagnostic frequency proxy (Hz)
  - primary_role       : Engineering function summary
"""

from dataclasses import dataclass, asdict
import json
import math
from typing import Dict, List, Tuple


WATERMARK = {
    "author": "Justin Ronald Moser",
    "organization": "Moser Building & Carpentry LLC",
    "repository": "voynichmanuscript/5d-topological-commons",
    "framework": "HL-TASN Graded TPMS Variable-Compliance Model",
}


@dataclass(frozen=True)
class ApplicationSpec:
    app_id: str
    domain: str
    geometry_mask: str
    dims_m: Tuple[float, float, float]
    wavenumber_k: Tuple[float, float, float]
    base_wall_param: float
    density_kg_m3: float
    squishiness: float
    schwarz_blend: float
    primary_role: str


@dataclass
class EvaluationReport:
    app_id: str
    domain: str
    geometry_mask: str
    squishiness: float
    stiffness_ratio: float
    fill_fraction: float
    envelope_vol_L: float
    solid_vol_L: float
    void_vol_L: float
    mass_kg: float
    f0_resonant_hz: float
    primary_role: str


APPLICATIONS: List[ApplicationSpec] = [
    ApplicationSpec(
        app_id="bubble_dome_wall_node",
        domain="Architecture & Zero-Lumber Masonry",
        geometry_mask="curved_shell",
        dims_m=(2.40, 0.25, 1.80),
        wavenumber_k=(2.0, 1.5, 2.0),
        base_wall_param=0.34,
        density_kg_m3=1850.0,
        squishiness=0.25,
        schwarz_blend=0.30,
        primary_role="Load-bearing ceramic-polymer dome block with compliant thermal seal & standing-seam copper cap",
    ),
    ApplicationSpec(
        app_id="marine_hull_docking_panel",
        domain="Marine & Buoyancy Structures",
        geometry_mask="panel",
        dims_m=(1.20, 0.05, 0.60),
        wavenumber_k=(2.2, 1.0, 2.0),
        base_wall_param=0.36,
        density_kg_m3=1650.0,
        squishiness=0.65,
        schwarz_blend=0.35,
        primary_role="Impact-damping outer skin with buoyant void chambers and stiff inner hull backing",
    ),
    ApplicationSpec(
        app_id="high_strength_frame_tube",
        domain="Tubing, Frames & Structural Conduits",
        geometry_mask="tube",
        dims_m=(0.04, 0.04, 0.60),
        wavenumber_k=(2.5, 2.5, 1.0),
        base_wall_param=0.45,
        density_kg_m3=2700.0,
        squishiness=0.15,
        schwarz_blend=0.20,
        primary_role="High-stiffness load tube with vibration-damping inner lattice and internal cable conduit",
    ),
    ApplicationSpec(
        app_id="robotic_wrist_gripper_collar",
        domain="Robotics & Compliant Actuation",
        geometry_mask="collar_sphere",
        dims_m=(0.14, 0.14, 0.14),
        wavenumber_k=(1.6, 1.6, 1.6),
        base_wall_param=0.30,
        density_kg_m3=1100.0,
        squishiness=0.70,
        schwarz_blend=0.25,
        primary_role="High-squish compliant gripper/wrist collar with pneumatic routing and stiff spine",
    ),
    ApplicationSpec(
        app_id="ev_battery_crash_thermal_node",
        domain="Automotive & Energy Storage",
        geometry_mask="panel",
        dims_m=(0.60, 0.12, 0.40),
        wavenumber_k=(2.0, 2.0, 1.5),
        base_wall_param=0.42,
        density_kg_m3=2700.0,
        squishiness=0.45,
        schwarz_blend=0.30,
        primary_role="High-squish outer crush zone protecting rigid cell bays with integrated hydronic cooling loops",
    ),
    ApplicationSpec(
        app_id="biomechanical_orthotic_sole",
        domain="Footwear & Impact Cushioning",
        geometry_mask="panel",
        dims_m=(0.30, 0.03, 0.11),
        wavenumber_k=(1.8, 1.8, 2.2),
        base_wall_param=0.28,
        density_kg_m3=1020.0,
        squishiness=0.75,
        schwarz_blend=0.20,
        primary_role="Soft heel strike cushion grading into a stiff torsional arch and breathable channels",
    ),
    ApplicationSpec(
        app_id="avionics_cold_plate_isolator",
        domain="Aerospace & Thermal-Vibration Control",
        geometry_mask="panel",
        dims_m=(0.35, 0.04, 0.35),
        wavenumber_k=(2.4, 2.4, 2.0),
        base_wall_param=0.40,
        density_kg_m3=2700.0,
        squishiness=0.35,
        schwarz_blend=0.25,
        primary_role="Rigid thermal conduction core with elastomeric isolator feet and two-phase coolant passages",
    ),
    ApplicationSpec(
        app_id="acoustic_hvac_baffle_panel",
        domain="Acoustics & Passive Airflow",
        geometry_mask="panel",
        dims_m=(1.20, 0.06, 0.60),
        wavenumber_k=(1.8, 1.8, 1.2),
        base_wall_param=0.24,
        density_kg_m3=1400.0,
        squishiness=0.60,
        schwarz_blend=0.15,
        primary_role="Porous sound-absorbing lattice face paired with HVAC diffusion channels and radiant loops",
    ),
    ApplicationSpec(
        app_id="progressive_suspension_bump_stop",
        domain="Suspension & Jounce Damping",
        geometry_mask="collar_sphere",
        dims_m=(0.11, 0.11, 0.14),
        wavenumber_k=(1.5, 1.5, 2.4),
        base_wall_param=0.38,
        density_kg_m3=1150.0,
        squishiness=0.65,
        schwarz_blend=0.35,
        primary_role="Progressive squish jounce bumper transitioning into a stiff anti-bottom-out barrier",
    ),
    ApplicationSpec(
        app_id="prosthetic_socket_interface",
        domain="Biomedical & Pressure Relief",
        geometry_mask="tube",
        dims_m=(0.16, 0.16, 0.22),
        wavenumber_k=(1.7, 1.7, 1.7),
        base_wall_param=0.32,
        density_kg_m3=1200.0,
        squishiness=0.70,
        schwarz_blend=0.20,
        primary_role="Soft compliant inner liner for pressure relief and airflow inside a rigid composite shell",
    ),
    ApplicationSpec(
        app_id="railway_tie_plate_isolator",
        domain="Heavy Rail & Ground Isolation",
        geometry_mask="panel",
        dims_m=(0.40, 0.05, 0.25),
        wavenumber_k=(2.2, 2.2, 1.8),
        base_wall_param=0.46,
        density_kg_m3=2300.0,
        squishiness=0.40,
        schwarz_blend=0.30,
        primary_role="High-load track vibration isolator with acoustic attenuation pockets and drainage paths",
    ),
    ApplicationSpec(
        app_id="submersible_fairing_crush_panel",
        domain="Subsea & High-Pressure Fairings",
        geometry_mask="panel",
        dims_m=(0.80, 0.08, 0.50),
        wavenumber_k=(2.0, 1.2, 2.0),
        base_wall_param=0.44,
        density_kg_m3=1550.0,
        squishiness=0.50,
        schwarz_blend=0.40,
        primary_role="Isostatic buoyancy voids with compliant impact crush layer and reinforced mounting bosses",
    ),
]


def hybrid_tpms_field(
    x: float,
    y: float,
    z: float,
    k: Tuple[float, float, float],
    schwarz_blend: float,
) -> float:
    """Evaluate blended Gyroid and Schwarz-P triply periodic minimal surface field."""
    ax, by, cz = x * k[0], y * k[1], z * k[2]
    gyroid = (
        math.sin(ax) * math.cos(by)
        + math.sin(by) * math.cos(cz)
        + math.sin(cz) * math.cos(ax)
    )
    schwarz_p = math.cos(ax) + math.cos(by) + math.cos(cz)
    return (1.0 - schwarz_blend) * gyroid + schwarz_blend * schwarz_p


def in_geometry_mask(mask: str, nx: float, ny: float, nz: float) -> bool:
    """Normalized [-1.0, 1.0]^3 spatial mask for each application geometry."""
    if mask == "tube":
        r = math.hypot(nx, ny)
        return 0.55 <= r <= 1.0
    if mask == "collar_sphere":
        return (nx * nx + ny * ny + nz * nz) <= 1.0
    if mask == "curved_shell":
        # Slight radial arch profile along nx
        arch_offset = 0.12 * (1.0 - nx * nx)
        return -1.0 <= nx <= 1.0 and (-1.0 + arch_offset) <= ny <= 1.0 and -1.0 <= nz <= 1.0
    return True


def evaluate_application(spec: ApplicationSpec, grid_n: int = 11) -> EvaluationReport:
    """Compute volume, mass, compliance gradient ratio, and f0 acoustic proxy."""
    squish = max(0.0, min(1.0, spec.squishiness))
    lx, ly, lz = spec.dims_m
    total_box_vol_m3 = lx * ly * lz

    env_count = 0
    solid_count = 0

    for i in range(grid_n):
        nx = -1.0 + 2.0 * i / (grid_n - 1)
        # Graduated "squishiness" factor: 0.0 at stiff/load side -> 1.0 at compliant side
        squish_gradient = 0.5 * (nx + 1.0)
        local_wall = spec.base_wall_param * (1.0 - 0.40 * squish * squish_gradient)
        threshold = max(0.08, local_wall)

        for j in range(grid_n):
            ny = -1.0 + 2.0 * j / (grid_n - 1)
            for m in range(grid_n):
                nz = -1.0 + 2.0 * m / (grid_n - 1)
                if not in_geometry_mask(spec.geometry_mask, nx, ny, nz):
                    continue
                env_count += 1
                val = hybrid_tpms_field(
                    nx * math.pi,
                    ny * math.pi,
                    nz * math.pi,
                    spec.wavenumber_k,
                    spec.schwarz_blend,
                )
                if abs(val) <= threshold:
                    solid_count += 1

    mask_ratio = env_count / max(1, grid_n**3)
    envelope_vol_m3 = total_box_vol_m3 * mask_ratio
    fill_fraction = solid_count / max(1, env_count)
    solid_vol_m3 = envelope_vol_m3 * fill_fraction
    void_vol_m3 = max(0.0, envelope_vol_m3 - solid_vol_m3)
    mass_kg = solid_vol_m3 * spec.density_kg_m3

    # Ratio of stiff-end wall parameter to compliant-end wall parameter
    stiff_w = max(0.08, spec.base_wall_param)
    soft_w = max(0.08, spec.base_wall_param * (1.0 - 0.40 * squish))
    stiffness_ratio = round(stiff_w / soft_w, 2)

    # Fundamental resonance / tap-diagnostic frequency proxy (Hz)
    compliance_factor = max(0.05, fill_fraction * (1.25 - 0.55 * squish))
    f0_hz = round(420.0 * math.sqrt(compliance_factor), 1)

    return EvaluationReport(
        app_id=spec.app_id,
        domain=spec.domain,
        geometry_mask=spec.geometry_mask,
        squishiness=round(squish, 2),
        stiffness_ratio=stiffness_ratio,
        fill_fraction=round(fill_fraction, 3),
        envelope_vol_L=round(envelope_vol_m3 * 1000.0, 2),
        solid_vol_L=round(solid_vol_m3 * 1000.0, 2),
        void_vol_L=round(void_vol_m3 * 1000.0, 2),
        mass_kg=round(mass_kg, 2),
        f0_resonant_hz=f0_hz,
        primary_role=spec.primary_role,
    )


def run_suite(grid_n: int = 11) -> Dict[str, object]:
    reports = [asdict(evaluate_application(app, grid_n=grid_n)) for app in APPLICATIONS]
    return {
        "watermark": WATERMARK,
        "grid_resolution_per_axis": grid_n,
        "application_count": len(reports),
        "applications": reports,
    }


def print_summary_table(reports: List[Dict[str, object]]) -> None:
    print(f"\n=== {WATERMARK['framework']} | {WATERMARK['organization']} ===")
    print(f"{'APPLICATION':<32} {'SQUISH':>6} {'FILL':>6} {'VOID(L)':>8} {'MASS(kg)':>9} {'f0(Hz)':>8}")
    print("-" * 74)
    for row in reports:
        print(
            f"{row['app_id']:<32} "
            f"{row['squishiness']:>6.2f} "
            f"{row['fill_fraction']:>6.3f} "
            f"{row['void_vol_L']:>8.2f} "
            f"{row['mass_kg']:>9.2f} "
            f"{row['f0_resonant_hz']:>8.1f}"
        )


if __name__ == "__main__":
    payload = run_suite(grid_n=11)
    print_summary_table(payload["applications"])  # type: ignore[arg-type]
    print("\nJSON Payload:")
    print(json.dumps(payload, indent=2))
