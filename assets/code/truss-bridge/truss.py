"""Pedestrian truss bridge design - ENGRD 2020 portfolio problem.

Planar, pin-jointed, statically determinate trusses (pin at left support,
roller at right). Member forces are found by the method of joints written as
one linear system; deflection by the unit-load (virtual work) method.
Units: N, m, Pa, kg.
"""
import itertools
import numpy as np

G = 9.81
SPAN, N_PANELS, WIDTH = 12.0, 6, 2.0
TOTAL_LOAD = 30e3              # N, whole bridge
LOAD_PER_TRUSS = TOTAL_LOAD / 2
FS_REQ = 2.0
DEFL_LIMIT = 0.025             # m
SLENDER_COMP, SLENDER_TENS = 200, 300   # max KL/r (good practice, AISC)

MATERIALS = {
    "Aluminum 6061-T6": dict(E=68.9e9, Sy=276e6, rho=2700),
    "Steel A500 Gr. C": dict(E=200e9, Sy=317e6, rho=7850),
}

# Standard round-tube sizes: outside diameter and wall thickness in inches
IN = 0.0254
OD_IN = [1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 3.5, 4.0]
T_IN = [0.065, 0.083, 0.125, 0.188, 0.250]


def tube(od_in, t_in):
    D, t = od_in * IN, t_in * IN
    d = D - 2 * t
    A = np.pi / 4 * (D**2 - d**2)
    I = np.pi / 64 * (D**4 - d**4)
    return dict(name=f'{od_in:g}" OD x {t_in:.3f}" wall', D=D, t=t, A=A, I=I,
                r=np.sqrt(I / A))


CATALOG = sorted((tube(o, t) for o, t in itertools.product(OD_IN, T_IN)
                  if t <= o / 6), key=lambda s: s["A"])


# --------------------------------------------------------------- geometry
def geometry(kind, h, n=N_PANELS, L=SPAN):
    """Return nodes (x,y), members (i,j), member group names, bottom nodes."""
    p = L / n
    nodes, members, groups = [], [], []
    bottom = list(range(n + 1))
    nodes += [(i * p, 0.0) for i in bottom]

    def add(i, j, g):
        members.append((i, j)); groups.append(g)

    for i in range(n):
        add(i, i + 1, "Bottom chord")
    if kind in ("Pratt", "Howe"):
        top = {i: len(nodes) + i - 1 for i in range(1, n)}   # top nodes x=p..L-p
        nodes += [(i * p, h) for i in range(1, n)]
        for i in range(1, n - 1):
            add(top[i], top[i + 1], "Top chord")
        add(0, top[1], "Top chord")            # inclined end posts
        add(n, top[n - 1], "Top chord")
        for i in range(1, n):
            add(i, top[i], "Verticals")
        for i in range(1, n - 1):              # interior diagonals
            left_half = i < n / 2
            if kind == "Pratt":   # slope down toward midspan -> tension
                a, b = (top[i], i + 1) if left_half else (i, top[i + 1])
            else:                 # Howe: slope up toward midspan -> compression
                a, b = (i, top[i + 1]) if left_half else (top[i], i + 1)
            add(a, b, "Diagonals")
    elif kind == "Warren":
        top = {i: len(nodes) + i for i in range(n)}          # top at mid-panels
        nodes += [((i + 0.5) * p, h) for i in range(n)]
        for i in range(n - 1):
            add(top[i], top[i + 1], "Top chord")
        for i in range(n):
            add(i, top[i], "Diagonals")
            add(top[i], i + 1, "Diagonals")
    else:
        raise ValueError(kind)
    nodes = np.array(nodes)
    assert len(members) + 3 == 2 * len(nodes), "truss is not statically determinate"
    return nodes, members, groups, bottom


def lengths(nodes, members):
    return np.array([np.linalg.norm(nodes[j] - nodes[i]) for i, j in members])


# --------------------------------------------------------------- statics
def solve(nodes, members, loads, pin, roller):
    """Method of joints as a linear system. loads: (nnode,2) array (N).
    Returns member forces (tension +) and reactions (Ax, Ay, By)."""
    nn, m = len(nodes), len(members)
    Aeq = np.zeros((2 * nn, m + 3))
    for k, (i, j) in enumerate(members):
        u = (nodes[j] - nodes[i]) / np.linalg.norm(nodes[j] - nodes[i])
        Aeq[2 * i:2 * i + 2, k] += u      # tension pulls node i toward j
        Aeq[2 * j:2 * j + 2, k] -= u
    Aeq[2 * pin, m] = 1; Aeq[2 * pin + 1, m + 1] = 1; Aeq[2 * roller + 1, m + 2] = 1
    sol = np.linalg.solve(Aeq, -loads.reshape(-1))
    return sol[:m], sol[m:]


def pedestrian_loads(nodes, bottom):
    """15 kN per truss, uniformly distributed -> tributary-length nodal loads."""
    F = np.zeros_like(nodes)
    p = SPAN / N_PANELS
    w = LOAD_PER_TRUSS / SPAN
    for b in bottom:
        trib = p / 2 if b in (bottom[0], bottom[-1]) else p
        F[b, 1] -= w * trib
    return F


def self_weight_loads(nodes, members, A, rho):
    F = np.zeros_like(nodes)
    W = rho * A * lengths(nodes, members) * G
    for (i, j), w in zip(members, W):
        F[i, 1] -= w / 2; F[j, 1] -= w / 2
    return F


# --------------------------------------------------------------- capacity
def capacity(sec, Lm, mat):
    """Return (tension capacity, compression capacity) in N (no FS)."""
    E, Sy = mat["E"], mat["Sy"]
    lam = Lm / sec["r"]                        # K = 1 (pinned ends)
    Cc = np.sqrt(2 * np.pi**2 * E / Sy)
    if lam >= Cc:
        scr = np.pi**2 * E / lam**2            # Euler
    else:
        scr = Sy - (Sy * lam / (2 * np.pi))**2 / E   # Johnson parabola
    return Sy * sec["A"], scr * sec["A"]


def ok(sec, N, Lm, mat):
    T, C = capacity(sec, Lm, mat)
    lam = Lm / sec["r"]
    if N >= 0:
        return FS_REQ * N <= T and lam <= SLENDER_TENS
    # compression: global buckling, slenderness, and local (wall) buckling,
    # using the AISC non-slender limit D/t <= 0.11 E/Sy
    dt_ok = sec["D"] / sec["t"] <= 0.11 * mat["E"] / mat["Sy"]
    return FS_REQ * -N <= C and lam <= SLENDER_COMP and dt_ok


def unit_load_deflection(nodes, members, N, A, E, node, pin, roller):
    """Vertical deflection (m, down +) at `node` by the unit-load method."""
    unit = np.zeros_like(nodes); unit[node, 1] = -1.0
    n, _ = solve(nodes, members, unit, pin, roller)
    Lm = lengths(nodes, members)
    return float(np.sum(N * n * Lm / (A * E))), n


# --------------------------------------------------------------- design
def design(kind, h, mat_name, grouped=True, verbose=False):
    mat = MATERIALS[mat_name]
    nodes, members, groups, bottom = geometry(kind, h)
    pin, roller = bottom[0], bottom[-1]
    Lm = lengths(nodes, members)
    m = len(members)
    keys = groups if grouped else [f"m{k}" for k in range(m)]
    uniq = list(dict.fromkeys(keys))
    pick = {g: 0 for g in uniq}                 # index into CATALOG
    Fped = pedestrian_loads(nodes, bottom)
    history = []
    for it in range(30):
        A = np.array([CATALOG[pick[g]]["A"] for g in keys])
        loads = Fped + self_weight_loads(nodes, members, A, mat["rho"])
        N, R = solve(nodes, members, loads, pin, roller)
        changed = False
        for g in uniq:
            idx = [k for k in range(m) if keys[k] == g]
            for s in range(len(CATALOG)):
                if all(ok(CATALOG[s], N[k], Lm[k], mat) for k in idx):
                    break
            else:
                raise RuntimeError("no section works")
            if s != pick[g]:
                pick[g] = s; changed = True
        # deflection check at every bottom node; upsize if needed
        A = np.array([CATALOG[pick[g]]["A"] for g in keys])
        loads = Fped + self_weight_loads(nodes, members, A, mat["rho"])
        N, R = solve(nodes, members, loads, pin, roller)
        defl = [unit_load_deflection(nodes, members, N, A, mat["E"], b, pin, roller)[0]
                for b in bottom]
        dmax = max(defl)
        if dmax > DEFL_LIMIT:
            # upsize the group giving the most deflection reduction per kg
            best, best_g = -1, None
            for g in uniq:
                if pick[g] + 1 >= len(CATALOG):
                    continue
                trial = dict(pick); trial[g] += 1
                At = np.array([CATALOG[trial[q]]["A"] for q in keys])
                d_new = unit_load_deflection(nodes, members, N, At, mat["E"],
                                             bottom[len(bottom)//2], pin, roller)[0]
                dmass = mat["rho"] * np.sum((At - A) * Lm)
                gain = (dmax - d_new) / dmass
                if gain > best:
                    best, best_g = gain, g
            pick[best_g] += 1; changed = True
        mass = mat["rho"] * np.sum(A * Lm)
        history.append((it, mass, dmax))
        if not changed:
            break
    secs = [CATALOG[pick[g]] for g in keys]
    caps = [capacity(s, l, mat) for s, l in zip(secs, Lm)]
    fs = np.array([c[0] / n if n > 0 else (c[1] / -n if n < 0 else np.inf)
                   for c, n in zip(caps, N)])
    return dict(kind=kind, h=h, mat=mat_name, nodes=nodes, members=members,
                groups=groups, keys=keys, secs=secs, N=N, R=R, L=Lm, A=A,
                fs=fs, defl=defl, dmax=dmax, mass_truss=mass,
                mass_bridge=2 * mass, history=history, bottom=bottom,
                pin=pin, roller=roller, Fped=Fped, loads=loads, matprops=mat)


if __name__ == "__main__":
    rows = []
    for kind, h, mat in itertools.product(["Pratt", "Howe", "Warren"],
                                          [2.0, 2.5, 3.0], MATERIALS):
        d = design(kind, h, mat)
        rows.append(d)
        print(f"{kind:7s} h={h:.1f} {mat:18s} mass(2 trusses)={d['mass_bridge']:7.1f} kg"
              f"  dmax={d['dmax']*1e3:5.2f} mm  minFS={d['fs'].min():.2f}")
    best = min(rows, key=lambda d: d["mass_bridge"])
    print("BEST", best["kind"], best["h"], best["mat"], best["mass_bridge"])
