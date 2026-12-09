# Author: Justin Ronald Moser | Moser Building & Carpentry LLC
# File: hl_tasn_planner.py | Repo: 5d-topological-commons
import json, math


def field(x, y, z, kx, ky, kz):
    a, b, c = x * kx, y * ky, z * kz
    g = math.sin(a) * math.cos(b) + math.sin(b) * math.cos(c) + math.sin(c) * math.cos(a)
    return g + 0.25 * (math.cos(a) + math.cos(b) + math.cos(c))


def inside(shape, nx, ny, nz):
    if shape == "tube":
        r = math.hypot(nx, ny)
        return 0.55 <= r <= 1.0
    if shape == "toy":
        return (nx * nx + ny * ny + nz * nz) <= 1.0
    return True


def plan(name, shape, dims, k, w, rho, n=10):
    lx, ly, lz = dims
    in_env = solid = 0
    for i in range(n):
        nx = -1.0 + 2.0 * i / (n - 1)
        for j in range(n):
            ny = -1.0 + 2.0 * j / (n - 1)
            for m in range(n):
                nz = -1.0 + 2.0 * m / (n - 1)
                if not inside(shape, nx, ny, nz):
                    continue
                in_env += 1
                v = field(nx * math.pi, ny * math.pi, nz * math.pi, *k)
                if abs(v) <= w:
                    solid += 1
    box_v = lx * ly * lz
    env_v = box_v * (in_env / (n**3))
    fill = solid / max(1, in_env)
    sol_v = env_v * fill
    return {
        "build": name,
        "fill": round(fill, 3),
        "solid_L": round(sol_v * 1000, 3),
        "void_L": round((env_v - sol_v) * 1000, 3),
        "mass_kg": round(sol_v * rho, 3),
    }


if __name__ == "__main__":
    builds = [
        ("boat_wall", "panel", (1.0, 0.04, 0.5), (2.0, 1.0, 2.0), 0.35, 1600),
        ("bike_tube", "tube", (0.04, 0.04, 0.6), (2.5, 2.5, 1.0), 0.45, 2700),
        ("toy_core", "toy", (0.12, 0.12, 0.12), (1.5, 1.5, 1.5), 0.28, 1050),
    ]
    print(json.dumps([plan(*b) for b in builds], indent=2))
