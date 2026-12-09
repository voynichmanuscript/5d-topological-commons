# Author: Justin Ronald Moser | Moser Building & Carpentry LLC
# File: hl_tasn_master.py | Repo: 5d-topological-commons
import json, math

README = """HL-TASN (Harmonic-Lattice Thermal & Acoustic Structural Node)
Stdlib-only Python model for GitHub & Pydroid 3.
Evaluates blended gyroid + Schwarz P + radial core lattice
across wall band widths (w), returning fill, mass saved, and f0_hz.
Run: python hl_tasn_master.py (or print(README) for docs)."""


def field(x: float, y: float, z: float, k: float = 1.0, core: float = 0.25) -> float:
    if k <= 0.0 or core < 0.0:
        raise ValueError("k>0 core>=0")
    a, b, c = x * k, y * k, z * k
    g = math.sin(a) * math.cos(b) + math.sin(b) * math.cos(c) + math.sin(c) * math.cos(a)
    p = 0.25 * (math.cos(a) + math.cos(b) + math.cos(c))
    r2 = (x * x + y * y + z * z) / max(1e-9, 3.0 * k * k)
    return g + p + core * math.exp(-2.0 * r2)


def run(n: int = 12, lim: float = 3.14159, k: float = 1.0, walls=(0.2, 0.35, 0.5, 0.6)) -> dict:
    if n < 2 or lim <= 0.0 or not walls:
        raise ValueError("bad params")
    vals, step = [], (2.0 * lim) / (n - 1)
    for i in range(n):
        x = -lim + i * step
        for j in range(n):
            for m in range(n):
                v = field(x, -lim + j * step, -lim + m * step, k)
                if not math.isfinite(v):
                    raise ArithmeticError("non-finite")
                vals.append(v)
    tot, sweep = len(vals), []
    for w in walls:
        if w <= 0.0:
            raise ValueError("w>0")
        fill = sum(1 for v in vals if abs(v) <= w) / tot
        ms = 1.0 - fill
        f0 = round(420.0 * math.sqrt(max(0.05, fill * (1.2 - 0.4 * ms))), 2)
        sweep.append({"w": w, "fill": round(fill, 4), "saved": round(ms, 4), "f0_hz": f0})
    return {"n": tot, "rng": round(max(vals) - min(vals), 4), "sweep": sweep}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
