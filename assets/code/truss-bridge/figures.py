import itertools, json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyArrowPatch
from truss import *

OUT = "out/assets/images/truss-bridge/"
import os; os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
TENS, COMP, ZERO, INK = "#1f6fb4", "#c8442c", "#888888", "#222222"

final = design("Pratt", 2.0, "Aluminum 6061-T6")
nodes, members = final["nodes"], final["members"]


def node_names(n_nodes):
    return [f"L{i}" for i in range(7)] + [f"U{i}" for i in range(1, 6)]


NAMES = node_names(len(nodes))
MNAMES = [NAMES[i] + NAMES[j] for i, j in members]


def supports(ax, nodes, pin, roller, s=0.28):
    for k, kind in ((pin, "pin"), (roller, "roller")):
        x, y = nodes[k]
        ax.add_patch(Polygon([[x, y], [x - s, y - s * 1.3], [x + s, y - s * 1.3]],
                             closed=True, fc="white", ec=INK, lw=1.2, zorder=3))
        if kind == "roller":
            for dx in (-0.15, 0.15):
                ax.add_patch(Circle((x + dx, y - s * 1.3 - 0.08), 0.08, fc="white", ec=INK, lw=1, zorder=3))
            gy = y - s * 1.3 - 0.17
        else:
            gy = y - s * 1.3
        ax.plot([x - s * 1.4, x + s * 1.4], [gy, gy], color=INK, lw=1.2)
        for hx in np.linspace(x - s * 1.3, x + s * 1.1, 6):
            ax.plot([hx, hx + 0.12], [gy, gy - 0.12], color=INK, lw=0.7)


def draw_truss(ax, nodes, members, colors=None, lw=None, labels=True):
    for k, (i, j) in enumerate(members):
        c = colors[k] if colors else INK
        ax.plot(*zip(nodes[i], nodes[j]), color=c, lw=(lw[k] if lw else 2), solid_capstyle="round", zorder=2)
    ax.scatter(nodes[:, 0], nodes[:, 1], s=28, c="white", edgecolors=INK, zorder=4)


def arrow(ax, x, y, dx, dy, color, text=None, tx=0, ty=0, fs=9):
    ax.annotate("", xy=(x + dx, y + dy), xytext=(x, y),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.6, mutation_scale=12))
    if text:
        ax.text(x + tx, y + ty, text, color=color, fontsize=fs, ha="left" if (tx > 0 and abs(ty) < 0.6 and dy < 0 and abs(dx) < 1e-9 and fs == 9 and "joint" in text) else "center", va="center")


def finish(ax, fig, name, title=None):
    ax.set_aspect("equal"); ax.axis("off")
    if title: ax.set_title(title, loc="left", fontsize=12, fontweight="bold")
    fig.tight_layout(); fig.savefig(OUT + name, dpi=170, bbox_inches="tight"); plt.close(fig)


# 1. Concept sketches --------------------------------------------------------
fig, axs = plt.subplots(3, 1, figsize=(8, 6.6))
for ax, kind, note in zip(axs, ["Pratt", "Howe", "Warren"],
        ["diagonals slope toward midspan, so they carry tension; verticals carry compression",
         "diagonals slope away from midspan, so the long diagonals carry compression",
         "no verticals; diagonals alternate between tension and compression"]):
    nd, mm, gg, bb = geometry(kind, 2.5)
    draw_truss(ax, nd, mm)
    supports(ax, nd, bb[0], bb[-1])
    ax.set_title(f"{kind} truss: {note}", loc="left", fontsize=10)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_ylim(-0.7, 2.8)
fig.tight_layout(); fig.savefig(OUT + "concepts.png", dpi=170, bbox_inches="tight"); plt.close(fig)

# 2. Dimensioned drawing -------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 4.6))
draw_truss(ax, nodes, members)
supports(ax, nodes, 0, 6)
for k, (x, y) in enumerate(nodes):
    ax.text(x + (-0.45 if k == 0 else 0.45 if k == 6 else 0), y + (0.22 if y > 0 else -0.25 if k not in (0, 6) else 0.05), NAMES[k], ha="center", va="center", fontsize=9,
            fontweight="bold", color="#333")
# panel dimensions
yd = -0.95
for i in range(6):
    ax.annotate("", xy=(2 * i, yd), xytext=(2 * i + 2, yd), arrowprops=dict(arrowstyle="<->", lw=0.9))
    ax.text(2 * i + 1, yd + 0.12, "2.000 m", ha="center", fontsize=8)
ax.annotate("", xy=(0, yd - 0.5), xytext=(12, yd - 0.5), arrowprops=dict(arrowstyle="<->", lw=0.9))
ax.text(6, yd - 0.38, "Span 12.000 m (6 panels at 2.000 m)", ha="center", fontsize=9)
ax.annotate("", xy=(12.7, 0), xytext=(12.7, 2), arrowprops=dict(arrowstyle="<->", lw=0.9))
ax.text(12.85, 1, "h = 2.000 m", rotation=90, va="center", fontsize=9)
ax.plot([10, 12.8], [2, 2], ls=":", c="#999", lw=0.8); ax.plot([12, 12.8], [0, 0], ls=":", c="#999", lw=0.8)
ax.text(1.0, 1.2, "45°", fontsize=8, color="#555")
ax.text(-0.55, -0.35, "Pin", ha="center", fontsize=8); ax.text(12.6, -0.35, "Roller", ha="center", fontsize=8)
ax.set_xlim(-0.8, 13.4); ax.set_ylim(-1.8, 2.6)
finish(ax, fig, "dimensioned-drawing.png", "Pratt truss, one of two identical trusses, elevation")

# 3. FBD of whole truss ------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 4.4))
draw_truss(ax, nodes, members, colors=["#bbbbbb"] * len(members), lw=[1.5] * len(members))
ped = final["Fped"][:, 1]; sw = (final["loads"] - final["Fped"])[:, 1]
for k in range(7):
    if ped[k]:
        arrow(ax, nodes[k, 0], 0.0 - 0.02 + 0.9, 0, -0.85, "#333",
              f"{-ped[k]/1e3:.2f} kN", -0.35, 0.55)
for k in range(len(nodes)):
    arrow(ax, nodes[k, 0] + 0.18, nodes[k, 1] + 0.45, 0, -0.4, "#7a5195")
ax.text(6, 3.05, "Black: pedestrian load, 15 kN per truss in nodal loads (1.25 kN/m, tributary length)\n"
        "Purple: self-weight, each member's weight split half to each end node (total 0.34 kN per truss)",
        ha="center", fontsize=8.5)
R = final["R"]
arrow(ax, 0, -1.25, 0, 1.15, TENS, f"A$_y$ = {R[1]/1e3:.2f} kN", 0, -0.2)
arrow(ax, -1.3, 0, 1.2, 0, TENS, f"A$_x$ = {R[0]/1e3:.0f}", -1.3, 0.22)
arrow(ax, 12, -1.25, 0, 1.15, TENS, f"B$_y$ = {R[2]/1e3:.2f} kN", 0, -0.2)
ax.text(-0.35, -0.3, "A (pin)", ha="right", fontsize=8); ax.text(12.35, -0.3, "B (roller)", ha="left", fontsize=8)
ax.set_xlim(-1.8, 13); ax.set_ylim(-1.6, 3.3)
finish(ax, fig, "fbd-global.png", "Free-body diagram: entire truss")

# 4. Joint FBDs: L0 and U1 --------------------------------------------------
def joint_fbd(ax, k, title):
    x0, y0 = nodes[k]
    ax.add_patch(Circle((0, 0), 0.08, fc="white", ec=INK, zorder=4))
    for m, (i, j) in enumerate(members):
        if k in (i, j):
            other = j if i == k else i
            u = (nodes[other] - nodes[k]) / np.linalg.norm(nodes[other] - nodes[k])
            ax.plot([0, u[0]], [0, u[1]], color="#bbb", lw=2, zorder=1)
            arrow(ax, 0.15 * u[0], 0.15 * u[1], 0.75 * u[0], 0.75 * u[1], INK)
            f = final["N"][m] / 1e3
            ha = "right" if u[0] < -0.1 else "left" if u[0] > 0.1 else "center"
            ax.text(0.95 * u[0], 0.95 * u[1] + (0.12 if u[1] >= -0.1 else -0.12),
                    f"F$_{{{MNAMES[m]}}}$ = {abs(f):.2f} kN ({'T' if f > 0 else 'C'})",
                    ha=ha, fontsize=8.5, color=TENS if f > 0 else COMP)
    load = -final["loads"][k, 1] / 1e3
    arrow(ax, 0, 0.75, 0, -0.62, "#7a5195", f"{load:.2f} kN (joint load)", 0.1, 0.5)
    if k == 0:
        arrow(ax, 0, -0.85, 0, 0.72, TENS, f"A$_y$ = {R[1]/1e3:.2f} kN", 0, -1.0)
    ax.set_title(title, fontsize=10, loc="left")
    ax.set_xlim(-2.0, 2.2); ax.set_ylim(-1.35, 1.1); ax.set_aspect("equal"); ax.axis("off")

fig, axs = plt.subplots(1, 2, figsize=(10, 4.2))
joint_fbd(axs[0], 0, "Joint L0 (pin support A)")
joint_fbd(axs[1], 7, "Joint U1")
fig.text(0.5, 0.01, "Member forces drawn as tension (pulling away from the joint). The value shown is the solved "
         "magnitude; (C) means the real force pushes on the joint.", ha="center", fontsize=8)
fig.tight_layout(); fig.savefig(OUT + "fbd-joints.png", dpi=170, bbox_inches="tight"); plt.close(fig)

# 5. Member force diagram ---------------------------------------------------
def force_plot(N, name, title, fmt="{:+.2f}"):
    fig, ax = plt.subplots(figsize=(10, 4.0))
    cols = [TENS if n > 1e-6 * max(abs(N)) * 10 else COMP if n < -1e-3 * max(abs(N)) else ZERO for n in N]
    lws = [1.5 + 4 * abs(n) / max(abs(N)) for n in N]
    draw_truss(ax, nodes, members, cols, lws)
    supports(ax, nodes, 0, 6)
    for k, (i, j) in enumerate(members):
        mx, my = (nodes[i] + nodes[j]) / 2
        dx = 0.28 if abs(nodes[i, 0] - nodes[j, 0]) < 1e-6 else 0
        dy = 0.2 if abs(nodes[i, 1] - nodes[j, 1]) < 1e-6 else 0
        if nodes[i, 1] == 0 and nodes[j, 1] == 0: dy = -0.2
        ax.text(mx + dx, my + dy, fmt.format(N[k]), ha="center", va="center", fontsize=7.5,
                bbox=dict(fc="white", ec="none", pad=0.5))
    ax.plot([], [], c=TENS, lw=3, label="Tension (+)"); ax.plot([], [], c=COMP, lw=3, label="Compression (−)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=2, frameon=False, fontsize=9)
    ax.set_xlim(-0.6, 12.6); ax.set_ylim(-0.8, 2.5)
    finish(ax, fig, name, title)

force_plot(final["N"] / 1e3, "member-forces.png", "Member forces in kN (pedestrian load + self-weight)")
_, nvirt = unit_load_deflection(nodes, members, final["N"], final["A"], final["matprops"]["E"], 3, 0, 6)
force_plot(nvirt, "unit-load-forces.png", "Virtual member forces n from a 1 N load at midspan joint L3", "{:+.3f}")

# 6. Deflected shape --------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 3.6))
# displacement field by unit loads in x and y at every node (virtual work)
E = final["matprops"]["E"]; Lm = final["L"]; A = final["A"]; N = final["N"]
disp = np.zeros_like(nodes)
for k in range(len(nodes)):
    for d_ in (0, 1):
        U = np.zeros_like(nodes); U[k, d_] = 1.0
        n, _ = solve(nodes, members, U, 0, 6)
        disp[k, d_] = np.sum(N * n * Lm / (A * E))
scale = 40
draw_truss(ax, nodes, members, ["#cccccc"] * 21, [1.2] * 21)
draw_truss(ax, nodes + scale * disp, members, [TENS] * 21, [1.8] * 21)
supports(ax, nodes, 0, 6)
ax.text(6, -0.85 , f"Midspan deflection at L3 = {final['defl'][3]*1e3:.1f} mm (limit 25 mm). Shape exaggerated {scale}x.",
        ha="center", fontsize=9)
ax.set_xlim(-0.6, 12.6); ax.set_ylim(-1.1, 2.4)
finish(ax, fig, "deflected-shape.png", "Deflected shape under the design load")

# 7. Iteration comparison --------------------------------------------------
rows = []
for kind, h, mat in itertools.product(["Pratt", "Howe", "Warren"], [2.0, 2.5, 3.0], MATERIALS):
    d = design(kind, h, mat)
    rows.append(dict(kind=kind, h=h, mat=mat, mass=d["mass_bridge"], dmax=d["dmax"] * 1e3,
                     fs=float(d["fs"].min())))
json.dump(rows, open("out/iterations.json", "w"), indent=1)
fig, axs = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
for ax, mat in zip(axs, MATERIALS):
    for kind, mk, c in (("Pratt", "o", "#1f6fb4"), ("Howe", "s", "#e08a1e"), ("Warren", "^", "#4a9a5b")):
        r = [x for x in rows if x["kind"] == kind and x["mat"] == mat]
        ax.plot([x["h"] for x in r], [x["mass"] for x in r], marker=mk, color=c, label=kind)
    ax.set_title(mat, fontsize=10); ax.set_xlabel("Truss height h (m)"); ax.grid(alpha=0.3)
    ax.set_xticks([2.0, 2.5, 3.0]); ax.spines[["top", "right"]].set_visible(False)
axs[0].set_ylabel("Mass of both trusses (kg)"); axs[0].legend(frameon=False)
axs[0].annotate("Final design\n70.3 kg", xy=(2.0, final["mass_bridge"]), xytext=(2.25, 30),
                arrowprops=dict(arrowstyle="->"), fontsize=9)
axs[0].set_ylim(0, 230)
fig.tight_layout(); fig.savefig(OUT + "iterations.png", dpi=170, bbox_inches="tight"); plt.close(fig)

# 8. Final design drawing ---------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5.0))
gcol = {"Top chord": "#c8442c", "Bottom chord": "#1f6fb4", "Verticals": "#4a9a5b", "Diagonals": "#e08a1e"}
glw = {"Top chord": 5, "Bottom chord": 2.2, "Verticals": 2.6, "Diagonals": 2.6}
draw_truss(ax, nodes, members, [gcol[g] for g in final["groups"]], [glw[g] for g in final["groups"]])
supports(ax, nodes, 0, 6)
for k, (x, y) in enumerate(nodes):
    ax.text(x + (-0.4 if k == 0 else 0.4 if k == 6 else 0), y + (0.22 if y > 0 else -0.25 if k not in (0, 6) else 0.05), NAMES[k], ha="center", fontsize=8.5, color="#333")
seen = {}
for g, s in zip(final["groups"], final["secs"]):
    seen[g] = s
lines = []
for g in ["Top chord", "Bottom chord", "Verticals", "Diagonals"]:
    s = seen[g]
    ax.plot([], [], color=gcol[g], lw=glw[g] + 1,
            label=f"{g}{' + end posts' if g=='Top chord' else ''}: {s['name']} "
                  f"({s['D']*1e3:.1f} × {s['t']*1e3+1e-6:.2f} mm)")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=2, frameon=False, fontsize=8.5)
ax.text(6, 2.75, "Material: 6061-T6 aluminum round tube, all members  •  Span 12 m  •  h = 2 m  •  "
        "Two trusses 2 m apart  •  Mass 70.3 kg (both trusses)", ha="center", fontsize=8.5)
ax.set_xlim(-0.9, 12.9); ax.set_ylim(-0.8, 3.0)
finish(ax, fig, "final-design.png", "Final design: aluminum Pratt pony truss")

# 9. Bridge cross-section (end view) ----------------------------------------
fig, ax = plt.subplots(figsize=(5, 3.8))
for x in (0, 2):
    ax.plot([x, x], [0, 2], color=INK, lw=3)
    ax.add_patch(Circle((x, 2), 0.08, fc="#c8442c", ec=INK, zorder=3))
    ax.add_patch(Circle((x, 0), 0.05, fc="#1f6fb4", ec=INK, zorder=3))
ax.add_patch(Polygon([[0, 0.02], [2, 0.02], [2, 0.1], [0, 0.1]], fc="#d9c7a7", ec=INK))
ax.text(1, 0.25, "deck + floor beam\n(load path to bottom-chord joints)", ha="center", fontsize=8)
ax.annotate("", xy=(0, -0.3), xytext=(2, -0.3), arrowprops=dict(arrowstyle="<->"))
ax.text(1, -0.45, "2.0 m width", ha="center", fontsize=9)
ax.annotate("", xy=(-0.35, 0), xytext=(-0.35, 2), arrowprops=dict(arrowstyle="<->"))
ax.text(-0.5, 1, "2.0 m", rotation=90, va="center", fontsize=9)
for x in (0, 2):
    ax.plot([x, 1 + (x - 1) * 0.5], [1.0, 0.1], color="#777", lw=1, ls="--")
ax.text(1, 1.15, "knee braces\n(U-frame)", ha="center", fontsize=8, color="#555")
ax.text(1, 2.3, "15 kN to each truss", ha="center", fontsize=9)
ax.set_xlim(-0.8, 2.8); ax.set_ylim(-0.7, 2.5)
finish(ax, fig, "cross-section.png", "End view (section through bridge)")
print("done")
