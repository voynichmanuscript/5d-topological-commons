"""
d1_audit_addon.py — Point D.1 Audit, Two-Child Fault Ledger & Flexure Gate
Author / Origin: Justin Ronald Moser — Moser Building & Carpentry LLC
Repository Target: voynichmanuscript/5d-topological-commons
Dependencies: Python 3.10+ standard library only.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Dict, Iterable, List, Optional, Tuple


ORIGIN_WATERMARK = "Justin Ronald Moser | Moser Building & Carpentry LLC"
SUPPORTED_HEADER_SPANS_IN: Tuple[float, ...] = (8.0, 11.25, 14.0)


@dataclass
class FaultSpawnRecord:
    tick: int
    pod_id: str
    thermo_spawns: int
    epistemic_spawns: int
    reversibility_score: float  # [0.0, 1.0] — higher means easier to reverse
    cause: str


@dataclass
class FlexureGateResult:
    pod_id: str
    header_span_in: float
    load_ratio: float
    integrity_floor: float
    passed: bool
    reason: str


@dataclass
class SnapshotAuditResult:
    tick: int
    branch_id: str
    digest_valid: bool
    watermark_present: bool
    pod_set_intact: bool
    generation_monotonic: bool
    expected_sha256: str
    computed_sha256: str
    errors: List[str] = field(default_factory=list)


@dataclass
class D1AuditLedger:
    """Companion verifier and split-fault ledger for PointDStateMachine."""

    origin_watermark: str = ORIGIN_WATERMARK
    thermo_spawns_total: int = 0
    epistemic_spawns_total: int = 0
    pod_thermo_spawns: Dict[str, int] = field(default_factory=dict)
    pod_epistemic_spawns: Dict[str, int] = field(default_factory=dict)
    spawn_history: List[FaultSpawnRecord] = field(default_factory=list)
    last_verified_generation: int = -1
    baseline_pod_ids: Optional[Tuple[str, ...]] = None

    def record_two_child_spawns(
        self,
        tick: int,
        pod_id: str,
        cause: str,
        thermo_delta: int = 1,
        epistemic_delta: int = 1,
        reversibility_score: float = 0.5,
    ) -> FaultSpawnRecord:
        t_inc = max(0, int(thermo_delta))
        e_inc = max(0, int(epistemic_delta))
        rev = max(0.0, min(1.0, float(reversibility_score)))

        self.thermo_spawns_total += t_inc
        self.epistemic_spawns_total += e_inc
        self.pod_thermo_spawns[pod_id] = self.pod_thermo_spawns.get(pod_id, 0) + t_inc
        self.pod_epistemic_spawns[pod_id] = self.pod_epistemic_spawns.get(pod_id, 0) + e_inc

        rec = FaultSpawnRecord(
            tick=tick,
            pod_id=pod_id,
            thermo_spawns=t_inc,
            epistemic_spawns=e_inc,
            reversibility_score=round(rev, 4),
            cause=cause,
        )
        self.spawn_history.append(rec)
        return rec

    def sync_from_machine(self, machine: Any) -> int:
        """
        Derives split thermo/epistemic counts from PointDStateMachine.pods
        without mutating the machine's own counters.
        """
        recorded = 0
        tick = int(getattr(machine, "tick", 0))
        pods = getattr(machine, "pods", {})
        for pod_id, pod in sorted(pods.items()):
            total_logged = int(getattr(pod, "secondary_problems_spawned", 0))
            already = self.pod_thermo_spawns.get(pod_id, 0) + self.pod_epistemic_spawns.get(pod_id, 0)
            delta = max(0, total_logged - already)
            if delta == 0:
                continue
            # Split pairs into 1 thermo + 1 epistemic; odd remainder goes to epistemic if deception dominates
            pairs, rem = divmod(delta, 2)
            deception_gap = float(getattr(pod, "deception_gap", 0.0))
            t_add = pairs + (1 if (rem == 1 and deception_gap < 15.0) else 0)
            e_add = pairs + (1 if (rem == 1 and deception_gap >= 15.0) else 0)
            rev = max(0.05, min(1.0, float(getattr(pod, "structural_integrity", 0.5)) * 0.8))
            self.record_two_child_spawns(tick, pod_id, "machine_sync", t_add, e_add, rev)
            recorded += delta
        return recorded

    @staticmethod
    def evaluate_flexure_gate(
        pod_id: str,
        header_span_in: float,
        structural_integrity: float,
        demand_load: float,
        capacity_load: float,
    ) -> FlexureGateResult:
        """
        Enforces header-span flexure limits (8.0, 11.25, 14.0 in) prior to D+1 promotion.
        Longer spans tighten the integrity floor and load-ratio tolerance.
        """
        span = float(header_span_in)
        if span not in SUPPORTED_HEADER_SPANS_IN:
            return FlexureGateResult(
                pod_id=pod_id,
                header_span_in=span,
                load_ratio=round(demand_load / max(1e-9, capacity_load), 4),
                integrity_floor=0.75,
                passed=False,
                reason=f"unsupported_header_span:{span}",
            )

        span_floors = {8.0: 0.65, 11.25: 0.72, 14.0: 0.78}
        max_ratios = {8.0: 0.92, 11.25: 0.85, 14.0: 0.78}
        integrity_floor = span_floors[span]
        max_ratio = max_ratios[span]
        ratio = demand_load / max(1e-9, capacity_load)

        reasons: List[str] = []
        if structural_integrity < integrity_floor:
            reasons.append(f"integrity<{integrity_floor}")
        if ratio > max_ratio:
            reasons.append(f"load_ratio>{max_ratio}")

        passed = len(reasons) == 0
        return FlexureGateResult(
            pod_id=pod_id,
            header_span_in=span,
            load_ratio=round(ratio, 4),
            integrity_floor=integrity_floor,
            passed=passed,
            reason="ok" if passed else ";".join(reasons),
        )

    def canonical_snapshot_payload(
        self,
        tick: int,
        branch_id: str,
        reset_generation: int,
        phase: str,
        entropy_debt: float,
        tripped_fuses: Iterable[str],
        links: Iterable[Dict[str, Any]],
        pods_payload: Dict[str, Dict[str, Any]],
        origin: Optional[str] = None,
    ) -> Dict[str, Any]:
        return {
            "origin": self.origin_watermark if origin is None else origin,
            "tick": tick,
            "branch_id": branch_id,
            "reset_generation": reset_generation,
            "phase": phase,
            "entropy_debt": round(float(entropy_debt), 6),
            "tripped_fuses": sorted(str(f) for f in tripped_fuses),
            "links": sorted(
                [
                    {"src": str(l["src"]), "dst": str(l["dst"]), "open": bool(l["open"])}
                    for l in links
                ],
                key=lambda x: (x["src"], x["dst"]),
            ),
            "pods": {k: pods_payload[k] for k in sorted(pods_payload)},
        }

    @staticmethod
    def digest_payload(payload: Dict[str, Any]) -> str:
        raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return hashlib.sha256(raw).hexdigest()

    def verify_snapshot_record(
        self,
        snapshot: Any,
        reconstructed_payload: Dict[str, Any],
        expected_pod_ids: Optional[Iterable[str]] = None,
    ) -> SnapshotAuditResult:
        tick = int(getattr(snapshot, "tick", reconstructed_payload.get("tick", -1)))
        branch_id = str(getattr(snapshot, "branch_id", reconstructed_payload.get("branch_id", "")))
        expected_hash = str(getattr(snapshot, "sha256", "")).lower()
        computed_hash = self.digest_payload(reconstructed_payload).lower()

        errors: List[str] = []
        digest_valid = expected_hash == computed_hash
        if not digest_valid:
            errors.append("sha256_mismatch")

        watermark_present = reconstructed_payload.get("origin") == self.origin_watermark
        if not watermark_present:
            errors.append("origin_watermark_mismatch")

        payload_pods = tuple(sorted((reconstructed_payload.get("pods") or {}).keys()))
        if self.baseline_pod_ids is None:
            self.baseline_pod_ids = payload_pods
        target_ids = tuple(sorted(expected_pod_ids)) if expected_pod_ids is not None else self.baseline_pod_ids
        pod_set_intact = payload_pods == target_ids
        if not pod_set_intact:
            errors.append("pod_set_drift")

        gen = int(reconstructed_payload.get("reset_generation", 0))
        generation_monotonic = gen >= self.last_verified_generation
        if not generation_monotonic:
            errors.append("reset_generation_regression")
        else:
            self.last_verified_generation = gen

        return SnapshotAuditResult(
            tick=tick,
            branch_id=branch_id,
            digest_valid=digest_valid,
            watermark_present=watermark_present,
            pod_set_intact=pod_set_intact,
            generation_monotonic=generation_monotonic,
            expected_sha256=expected_hash,
            computed_sha256=computed_hash,
            errors=errors,
        )

    def audit_machine_snapshots(
        self,
        machine: Any,
        header_spans_by_pod: Dict[str, float],
    ) -> Dict[str, Any]:
        """
        Runs post-tick sync, flexure gates on all pods, and digest verification
        for every SnapshotRecord stored on a PointDStateMachine instance.
        """
        synced_events = self.sync_from_machine(machine)

        flexure_reports: List[Dict[str, Any]] = []
        pods = getattr(machine, "pods", {})
        pods_payload: Dict[str, Dict[str, Any]] = {}
        for pid, pod in sorted(pods.items()):
            span = header_spans_by_pod.get(pid, 11.25)
            gate = self.evaluate_flexure_gate(
                pod_id=pid,
                header_span_in=span,
                structural_integrity=float(getattr(pod, "structural_integrity", 0.0)),
                demand_load=float(getattr(pod, "rig_debt", 0.0)),
                capacity_load=float(getattr(machine.thresholds, "rig_debt_ceiling", 14.0)),
            )
            flexure_reports.append(gate.__dict__)
            pods_payload[pid] = {
                "units": int(getattr(pod, "unit_count", 0)),
                "spec": str(getattr(pod, "build_spec", "")),
                "w": round(float(getattr(pod, "water_reserve", 0.0)), 3),
                "e": round(float(getattr(pod, "energy_reserve", 0.0)), 3),
                "s": round(float(getattr(pod, "structural_integrity", 0.0)), 4),
                "b": round(float(getattr(pod, "biomass_index", 0.0)), 4),
                "rig": round(float(getattr(pod, "rig_debt", 0.0)), 3),
                "deception": round(float(getattr(pod, "deception_gap", 0.0)), 3),
                "quarantined": bool(getattr(pod, "quarantined", False)),
                "promoted": bool(getattr(pod, "promoted_d_plus_1", False)),
                "faults": list(getattr(pod, "fault_log", [])),
            }

        links_payload = [
            {
                "src": getattr(l, "src_pod", ""),
                "dst": getattr(l, "dst_pod", ""),
                "open": bool(getattr(l, "open_fuse", False)),
            }
            for l in getattr(machine, "links", [])
        ]

        snapshot_audits: List[Dict[str, Any]] = []
        for snap in getattr(machine, "snapshots", []):
            phase_val = getattr(snap, "phase", getattr(machine.phase, "value", str(machine.phase)))
            payload = self.canonical_snapshot_payload(
                tick=int(getattr(snap, "tick", getattr(machine, "tick", 0))),
                branch_id=str(getattr(snap, "branch_id", getattr(machine, "branch_id", "POINT-D"))),
                reset_generation=int(getattr(machine, "reset_generation", 0)),
                phase=str(phase_val),
                entropy_debt=float(getattr(machine, "entropy_debt", 0.0)),
                tripped_fuses=list(getattr(snap, "tripped_fuses", [])),
                links=links_payload,
                pods_payload=pods_payload,
            )
            audit = self.verify_snapshot_record(snap, payload, expected_pod_ids=pods.keys())
            snapshot_audits.append(audit.__dict__)

        return {
            "origin": self.origin_watermark,
            "synced_fault_events": synced_events,
            "thermo_spawns_total": self.thermo_spawns_total,
            "epistemic_spawns_total": self.epistemic_spawns_total,
            "flexure_gates": flexure_reports,
            "snapshot_audits": snapshot_audits,
        }


if __name__ == "__main__":
    @dataclass
    class _MockSnap:
        tick: int
        phase: str
        branch_id: str
        sha256: str
        tripped_fuses: List[str]
        quarantined_pods: List[str]

    @dataclass
    class _MockThresholds:
        rig_debt_ceiling: float = 14.0

    @dataclass
    class _MockPod:
        unit_count: int
        build_spec: str
        water_reserve: float
        energy_reserve: float
        structural_integrity: float
        biomass_index: float
        rig_debt: float
        deception_gap: float
        quarantined: bool = False
        promoted_d_plus_1: bool = False
        secondary_problems_spawned: int = 2
        fault_log: List[str] = field(default_factory=list)

    @dataclass
    class _MockLink:
        src_pod: str
        dst_pod: str
        open_fuse: bool

    @dataclass
    class _MockMachine:
        tick: int = 4
        branch_id: str = "POINT-D+1"
        reset_generation: int = 1
        phase: str = "BRANCH_D_PLUS_1"
        entropy_debt: float = 0.62
        thresholds: _MockThresholds = field(default_factory=_MockThresholds)
        pods: Dict[str, _MockPod] = field(default_factory=dict)
        links: List[_MockLink] = field(default_factory=list)
        snapshots: List[_MockSnap] = field(default_factory=list)

    ledger = D1AuditLedger()
    pods = {
        "POD-TPMS-A": _MockPod(16, "tpms_slip_bracket_cz5", 170.0, 110.0, 0.91, 0.80, 4.0, 2.0, promoted_d_plus_1=True),
        "POD-DRY-B": _MockPod(12, "dry_stack_biochar_catch", 150.0, 95.0, 0.86, 0.74, 5.5, 4.0, promoted_d_plus_1=True),
        "POD-SOL-C": _MockPod(24, "solar_swap_edge_hub", 115.0, 72.0, 0.74, 0.58, 11.2, 16.0, quarantined=True),
    }
    links = [_MockLink("POD-TPMS-A", "POD-DRY-B", True), _MockLink("POD-DRY-B", "POD-SOL-C", False)]
    pods_payload = {
        k: {
            "units": v.unit_count, "spec": v.build_spec, "w": v.water_reserve, "e": v.energy_reserve,
            "s": v.structural_integrity, "b": v.biomass_index, "rig": v.rig_debt,
            "deception": v.deception_gap, "quarantined": v.quarantined, "promoted": v.promoted_d_plus_1,
            "faults": v.fault_log,
        }
        for k, v in sorted(pods.items())
    }
    links_payload = [{"src": l.src_pod, "dst": l.dst_pod, "open": l.open_fuse} for l in links]
    canonical = ledger.canonical_snapshot_payload(
        4, "POINT-D+1", 1, "BRANCH_D_PLUS_1", 0.62, ["FUSE_RIG_DEBT:POD-SOL-C"], links_payload, pods_payload
    )
    snap_hash = ledger.digest_payload(canonical)
    machine = _MockMachine(
        pods=pods,
        links=links,
        snapshots=[_MockSnap(4, "BRANCH_D_PLUS_1", "POINT-D+1", snap_hash, ["FUSE_RIG_DEBT:POD-SOL-C"], ["POD-SOL-C"])],
    )

    spans = {"POD-TPMS-A": 14.0, "POD-DRY-B": 11.25, "POD-SOL-C": 8.0}
    report = ledger.audit_machine_snapshots(machine, spans)
    print(json.dumps(report, indent=2))
