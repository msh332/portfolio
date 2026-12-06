---
layout: project
title: Pedestrian Truss Bridge Design
description: ENGRD 2020 portfolio problem. A lightweight 12 m aluminum Pratt truss footbridge
technologies:
  - Python (NumPy, Matplotlib)
  - Statics / method of joints
  - Unit-load method
featured: true
image: /assets/images/truss-bridge/final-design.png
imagealt: Elevation of a 12 meter Pratt truss with a red top chord, blue bottom chord, green verticals and orange diagonals
---

<script>window.MathJax = { tex: { inlineMath: [['\\(', '\\)']] } };</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js" async></script>

## Executive summary

The Ithaca community needs a lightweight pedestrian bridge across a 12 m gorge. I designed the two
longitudinal trusses that carry it. The final design is a **6-panel Pratt truss, 2.0 m tall, built from
6061-T6 aluminum round tubes**, used as a *pony truss*: the deck hangs off the bottom chords and there is no
overhead bracing, so the 2.0 m height doesn't limit headroom.

| Requirement | Specification | Final design |
|---|---|---|
| Span | 12 m | 12.000 m (6 panels × 2.000 m) |
| Truss height | 2.0–3.0 m | 2.000 m |
| Bridge width | 2.0 m | 2.0 m (trusses 2.0 m apart) |
| Load | 30 kN total, uniform | 15 kN per truss + self-weight |
| Minimum factor of safety | 2.0 | **2.28** (lowest member, L2U2/L4U4) |
| Max vertical deflection | 25 mm | **14.3 mm** at midspan |
| Supports / structure | Pin + roller, planar, pin-jointed, symmetric, rigid | Yes (m + r = 2j, fully triangulated) |
| **Total truss mass** | minimize | **70.3 kg** (two trusses) |

## Design objectives and approach

1. Meet every specification above with a factor of safety of at least 2 against **yielding** (tension members)
   and **buckling** (compression members).
2. Keep deflection under 25 mm, checked with the unit-load (virtual work) method.
3. **Minimize mass.** For a fixed geometry, mass depends only on the cross-sections, so I wrote a short Python
   program that tries 18 combinations of truss type, height and material. For each one it picks the lightest
   standard tube that passes every check and repeats the analysis until the self-weight stops changing.

Members are grouped (top chord, bottom chord, verticals, diagonals), and all members in a group use the same tube.
This is a little heavier than sizing every member separately (6.2 kg for this design), but it is much simpler to
order and build.

**Design checks applied to every member (FS = 2.0):**

- Tension: $$2N \le \sigma_y A$$, with $$\sigma_y = 276$$ MPa for 6061-T6
- Compression, global buckling (pinned ends, K = 1): $$2\lvert N\rvert \le P_{cr}$$ with Euler
  $$P_{cr} = \pi^2 EI/L^2$$ when $$L/r > C_c = \sqrt{2\pi^2E/\sigma_y} = 70.2$$, or the Johnson parabola for stockier members
- Compression, local wall buckling: $$D/t \le 0.11E/\sigma_y = 27.5$$ (AISC limit for non-slender round tubes)
- Rigidity / practicality: $$L/r \le 200$$ in compression and $$\le 300$$ in tension, so no member is floppy

## Initial sketches and proposed geometry

I compared three common bridge-truss layouts, each with 6 panels of 2 m. With 6 panels the diagonals sit
at 45° when h = 2 m, and every deck floor beam lands on a joint, so the load only enters at the joints.

![Concept sketches]({{ "/assets/images/truss-bridge/concepts.png" | relative_url }})

<!-- HW-1 initial sketches: handwritten scan goes here -->

**Determinacy and rigidity check (Pratt):** j = 12 joints, m = 21 members, r = 3 reactions →
m + r = 24 = 2j. The truss is statically determinate and made entirely of triangles, so it is rigid.

![End view]({{ "/assets/images/truss-bridge/cross-section.png" | relative_url }}){: style="width: 360px"}

**Load path:** Pedestrians walk on a deck that sits on transverse floor beams. The beams span the 2 m between the
trusses and rest on the bottom-chord joints L0–L6. The bridge is symmetric about its centerline, so each truss takes
half the load: **15 kN, or 1.25 kN/m along the span**. Using tributary lengths, interior joints get 1.25 × 2 = 2.5 kN
and the end joints get 1.25 × 1 = 1.25 kN.

## Dimensioned engineering drawing

![Dimensioned drawing]({{ "/assets/images/truss-bridge/dimensioned-drawing.png" | relative_url }})

Joints on the bottom chord are labeled L0–L6 and joints on the top chord U1–U5. A member is named by its two end
joints (for example, U2L3).

## Free-body diagrams

**Self-weight:** each member weighs $$\rho A L g$$, and half of that weight is applied at each of its two end joints.
For the final design the self-weight is 0.345 kN per truss, about 2.3% of the pedestrian load.

![Global FBD]({{ "/assets/images/truss-bridge/fbd-global.png" | relative_url }})

<!-- HW-2 global FBD + reactions: handwritten scan goes here -->

**Support reactions (whole truss):**

- $$\Sigma F_x = 0 \Rightarrow A_x = 0$$, since there are no horizontal loads.
- $$\Sigma M_A = 0$$ with symmetric loading gives $$A_y = B_y = W/2$$, where W = 15 kN + 0.345 kN.
  So $$A_y = B_y = 7.67$$ kN.

![Joint FBDs]({{ "/assets/images/truss-bridge/fbd-joints.png" | relative_url }})

## Member-force analysis

<!-- HW-3 joint L0 + U1 FBDs and equilibrium: handwritten scan goes here -->

### Hand check at joint L0 (Given / Find / Plan / Solution / Reflection)

- **Given:** $$A_y = 7.67$$ kN; joint load at L0 = 1.28 kN (1.25 kN pedestrian + self-weight);
  end post L0U1 at 45°.
- **Find:** $$F_{L0U1}$$ and $$F_{L0L1}$$.
- **Plan:** Use the joint L0 FBD above. Assume both members are in tension and write two equilibrium equations.
- **Solution:**

$$\Sigma F_y = 0:\quad 7.67 - 1.28 + F_{L0U1}\sin 45^\circ = 0 \;\Rightarrow\; F_{L0U1} = -9.05\text{ kN (C)}$$

$$\Sigma F_x = 0:\quad F_{L0L1} + F_{L0U1}\cos 45^\circ = 0 \;\Rightarrow\; F_{L0L1} = +6.40\text{ kN (T)}$$

- **Reflection:** The inclined end post pushes on the support and the bottom chord pulls on it, which is what you
  expect at the end of a simply supported truss.

<!-- HW-4 method of sections: handwritten scan goes here -->

### Hand check at midspan (method of sections, pedestrian load only)

Cut through U2U3, U2L3 and L2L3, then take moments about the joint where the other two cut members meet:

$$\Sigma M_{U2}:\; F_{L2L3} = \frac{7.5(4) - 1.25(4) - 2.5(2)}{2.0} = 10.0 \text{ kN (T)},\qquad
\Sigma M_{L3}:\; F_{U2U3} = \frac{7.5(6) - 1.25(6) - 2.5(4) - 2.5(2)}{2.0} = 11.25\text{ kN (C)}$$

With self-weight added, the computer solution gives 10.23 kN and 11.51 kN. These are
slightly higher than the hand values, as expected.

### Complete solution

The Python program writes the method of joints for all 12 joints as one 24 × 24 linear system (2 equations per joint;
unknowns are 21 member forces + A<sub>x</sub>, A<sub>y</sub>, B<sub>y</sub>) and solves it. Tension is positive.

![Member forces]({{ "/assets/images/truss-bridge/member-forces.png" | relative_url }})

The diagonals in a Pratt truss slope down toward midspan, so they carry **tension**. The long, buckling-prone
members are therefore the cheap ones (tension needs only area), and compression is limited to the short verticals
and the top chord. That is why the Pratt came out lightest. The center vertical U3L3 carries almost zero force under
symmetric load, but it is still needed: it braces the top chord at U3 and carries load if the bridge is loaded on one side only.

## Material and cross-section selection

**Material.** I compared 6061-T6 aluminum (E = 68.9 GPa, σ<sub>y</sub> = 276 MPa, ρ = 2700 kg/m³) with A500
Gr. C structural steel (E = 200 GPa, σ<sub>y</sub> = 317 MPa, ρ = 7850 kg/m³). The forces are small (≤ 11.5 kN), so most
members end up at the smallest practical size and are governed by slenderness or buckling, not by stress.
Aluminum's density is about one third of steel's, so it wins clearly: **70 kg vs 130 kg** for the same Pratt geometry. It
also doesn't rust in a wet gorge.

**Cross-section.** Round tubes are the best shape for compression members because they have the same radius of gyration
in every direction, so they have no weak buckling axis. They also use material efficiently for the moment of inertia they provide. I chose from standard aluminum tube sizes (1"–4" OD, 0.065"–0.250" wall).

<!-- HW-5 stress and buckling checks: handwritten scan goes here -->

**Sample buckling check: end post L0U1**, 63.5 × 3.18 mm tube, L = 2.828 m:

$$A = 602\text{ mm}^2,\quad I = 274\times10^3\text{ mm}^4,\quad r = \sqrt{I/A} = 21.4\text{ mm},\quad L/r = 132 > 70.2 \Rightarrow \text{Euler}$$

$$P_{cr} = \frac{\pi^2 (68.9\times10^9)(2.745e-07)}{2.828^2} = 23.3\text{ kN},\qquad FS = \frac{23.3}{9.05} = 2.58 \ge 2 \checkmark$$

**Governing member: vertical L2U2**, 31.8 × 1.65 mm tube, L = 2.0 m, N = -1.32 kN:
$$P_{cr} = 3.01$$ kN, so FS = 2.28. This is the lowest factor of safety in the truss.

**Stress check, worst tension member: L2L3**, 25.4 × 1.65 mm tube:
$$\sigma = 10234/123\text{ mm}^2 = 83.1$$ MPa, so FS = 276/83.1 = 3.32.

### Stress and factor-of-safety table (final design)

| Member | Group | L (m) | Force N (kN) | Section | A (mm²) | σ = N/A (MPa) | KL/r | Capacity basis | FS |
|---|---|---|---|---|---|---|---|---|---|
| L0U1 | Top chord | 2.828 | -9.05 | 63.5 × 3.18 | 602 | -15.0 | 132 | Euler buckling | 2.58 |
| L6U5 | Top chord | 2.828 | -9.05 | 63.5 × 3.18 | 602 | -15.0 | 132 | Euler buckling | 2.58 |
| U1U2 | Top chord | 2.000 | -10.23 | 63.5 × 3.18 | 602 | -17.0 | 94 | Euler buckling | 4.56 |
| U2U3 | Top chord | 2.000 | -11.51 | 63.5 × 3.18 | 602 | -19.1 | 94 | Euler buckling | 4.05 |
| U3U4 | Top chord | 2.000 | -11.51 | 63.5 × 3.18 | 602 | -19.1 | 94 | Euler buckling | 4.05 |
| U4U5 | Top chord | 2.000 | -10.23 | 63.5 × 3.18 | 602 | -17.0 | 94 | Euler buckling | 4.56 |
| L0L1 | Bottom chord | 2.000 | +6.40 | 25.4 × 1.65 | 123 | +51.9 | 238 | Yield (tension) | 5.31 |
| L1L2 | Bottom chord | 2.000 | +6.40 | 25.4 × 1.65 | 123 | +51.9 | 238 | Yield (tension) | 5.31 |
| L2L3 | Bottom chord | 2.000 | +10.23 | 25.4 × 1.65 | 123 | +83.1 | 238 | Yield (tension) | 3.32 |
| L3L4 | Bottom chord | 2.000 | +10.23 | 25.4 × 1.65 | 123 | +83.1 | 238 | Yield (tension) | 3.32 |
| L4L5 | Bottom chord | 2.000 | +6.40 | 25.4 × 1.65 | 123 | +51.9 | 238 | Yield (tension) | 5.31 |
| L5L6 | Bottom chord | 2.000 | +6.40 | 25.4 × 1.65 | 123 | +51.9 | 238 | Yield (tension) | 5.31 |
| L1U1 | Verticals | 2.000 | +2.51 | 31.8 × 1.65 | 156 | +16.1 | 188 | Yield (tension) | 17.16 |
| L2U2 | Verticals | 2.000 | -1.32 | 31.8 × 1.65 | 156 | -8.5 | 188 | Euler buckling | 2.28 |
| L3U3 | Verticals | 2.000 | -0.04 | 31.8 × 1.65 | 156 | -0.2 | 188 | Euler buckling | ≫10 |
| L4U4 | Verticals | 2.000 | -1.32 | 31.8 × 1.65 | 156 | -8.5 | 188 | Euler buckling | 2.28 |
| L5U5 | Verticals | 2.000 | +2.51 | 31.8 × 1.65 | 156 | +16.1 | 188 | Yield (tension) | 17.16 |
| L3U4 | Diagonals | 2.828 | +1.81 | 31.8 × 1.65 | 156 | +11.6 | 265 | Yield (tension) | 23.82 |
| L4U5 | Diagonals | 2.828 | +5.43 | 31.8 × 1.65 | 156 | +34.8 | 265 | Yield (tension) | 7.94 |
| U1L2 | Diagonals | 2.828 | +5.43 | 31.8 × 1.65 | 156 | +34.8 | 265 | Yield (tension) | 7.94 |
| U2L3 | Diagonals | 2.828 | +1.81 | 31.8 × 1.65 | 156 | +11.6 | 265 | Yield (tension) | 23.82 |

Every member has FS ≥ 2.0. The top chord tube is set by local buckling: the thinnest wall that meets the
D/t ≤ 27.5 limit is 0.125". Most tension members are set by the L/r ≤ 300 rule rather than by stress.

## Vertical deflection (unit-load method)

The deflection at a joint is found by applying a virtual 1 N load there in the direction of the deflection you want.
That gives virtual member forces *n*. Then

$$\delta = \sum_i \frac{N_i\, n_i\, L_i}{A_i E}$$

where N<sub>i</sub> are the real member forces (pedestrian load + self-weight).
The largest deflection is at midspan joint L3:

![Unit-load forces]({{ "/assets/images/truss-bridge/unit-load-forces.png" | relative_url }})

| Member | L (m) | A (mm²) | N (kN) | n (–) | N·n·L/(AE) (mm) |
|---|---|---|---|---|---|
| L0L1 | 2.000 | 123 | +6.40 | +0.500 | 0.754 |
| L1L2 | 2.000 | 123 | +6.40 | +0.500 | 0.754 |
| L2L3 | 2.000 | 123 | +10.23 | +1.000 | 2.412 |
| L3L4 | 2.000 | 123 | +10.23 | +1.000 | 2.412 |
| L4L5 | 2.000 | 123 | +6.40 | +0.500 | 0.754 |
| L5L6 | 2.000 | 123 | +6.40 | +0.500 | 0.754 |
| U1U2 | 2.000 | 602 | -10.23 | -1.000 | 0.494 |
| U2U3 | 2.000 | 602 | -11.51 | -1.500 | 0.833 |
| U3U4 | 2.000 | 602 | -11.51 | -1.500 | 0.833 |
| U4U5 | 2.000 | 602 | -10.23 | -1.000 | 0.494 |
| L0U1 | 2.828 | 602 | -9.05 | -0.707 | 0.436 |
| L6U5 | 2.828 | 602 | -9.05 | -0.707 | 0.436 |
| L1U1 | 2.000 | 156 | +2.51 | +0.000 | 0.000 |
| L2U2 | 2.000 | 156 | -1.32 | -0.500 | 0.123 |
| L3U3 | 2.000 | 156 | -0.04 | +0.000 | -0.000 |
| L4U4 | 2.000 | 156 | -1.32 | -0.500 | 0.123 |
| L5U5 | 2.000 | 156 | +2.51 | +0.000 | 0.000 |
| U1L2 | 2.828 | 156 | +5.43 | +0.707 | 1.009 |
| U2L3 | 2.828 | 156 | +1.81 | +0.707 | 0.336 |
| L3U4 | 2.828 | 156 | +1.81 | +0.707 | 0.336 |
| L4U5 | 2.828 | 156 | +5.43 | +0.707 | 1.009 |
| **Sum** | | | | | **14.30** |

<!-- HW-6 unit-load hand calc: handwritten scan goes here -->

**δ<sub>L3</sub> = 14.3 mm < 25 mm ✓** (about span/839). I checked this number with an independent
direct-stiffness (matrix) solution of the same truss, which gave the same deflection to 0.001 mm.

![Deflected shape]({{ "/assets/images/truss-bridge/deflected-shape.png" | relative_url }})

## Total structural mass

| Group | Section (OD × wall) | Members per truss | Total length per truss (m) | Mass per truss (kg) |
|---|---|---|---|---|
| Top chord (incl. end posts) | 2.5" OD x 0.125" wall (63.5 × 3.18 mm) | 6 | 13.66 | 22.19 |
| Bottom chord | 1" OD x 0.065" wall (25.4 × 1.65 mm) | 6 | 12.00 | 3.99 |
| Verticals | 1.25" OD x 0.065" wall (31.8 × 1.65 mm) | 5 | 10.00 | 4.22 |
| Diagonals | 1.25" OD x 0.065" wall (31.8 × 1.65 mm) | 4 | 11.31 | 4.77 |
| **One truss** | | 21 | 46.97 | **35.2** |
| **Bridge (2 trusses)** | | 42 | 93.94 | **70.3** |

<!-- HW-7 mass calc: handwritten scan goes here -->

Mass = Σ ρ A L. This total covers the truss members only. The deck, floor beams, gusset plates and bolts were outside the
scope of this problem; a common allowance is +10–15% for connections.

## Comparison of design iterations

**Iteration 1 (first guess):** a steel Pratt truss at h = 2.5 m, chosen because a taller truss means smaller chord forces
(F ≈ M/h). It weighed 171 kg, much heavier than it needed to be. The program showed that almost no member was governed
by stress; minimum practical sizes and buckling set the sizes.

**Iteration 2 (switch to aluminum):** same geometry in 6061-T6 gave 81 kg. Aluminum's lower stiffness raises
deflection to about 10 mm, which is still far below the limit.

**Iteration 3 (add local buckling):** my first aluminum run picked a very thin 3" × 0.065" top chord (D/t = 46).
That passes the Euler check but would crinkle locally, so I added the D/t ≤ 27.5 limit. The mass went up from 54.5 kg to
70.3 kg, but now the design is realistic.

**Iteration 4 (sweep geometry):** I tried all 3 truss types × 3 heights × 2 materials:

![Iteration comparison]({{ "/assets/images/truss-bridge/iterations.png" | relative_url }})

| Truss | h (m) | Material | Mass, 2 trusses (kg) | Max deflection (mm) | Min FS |
|---|---|---|---|---|---|
| **Pratt** | **2.0** | **Aluminum 6061-T6** | **70.3** | 14.3 | 2.28 |
| Pratt | 2.5 | Aluminum 6061-T6 | 80.6 | 9.9 | 2.22 |
| Howe | 2.0 | Aluminum 6061-T6 | 88.0 | 20.7 | 2.10 |
| Pratt | 3.0 | Aluminum 6061-T6 | 100.5 | 7.5 | 2.86 |
| Howe | 2.5 | Aluminum 6061-T6 | 104.7 | 15.5 | 2.19 |
| Warren | 2.0 | Aluminum 6061-T6 | 109.3 | 14.0 | 2.53 |
| Howe | 3.0 | Aluminum 6061-T6 | 127.3 | 12.0 | 3.05 |
| Pratt | 2.0 | Steel A500 Gr. C | 130.1 | 6.7 | 2.06 |
| Howe | 2.0 | Steel A500 Gr. C | 136.6 | 8.6 | 2.05 |
| Warren | 2.5 | Aluminum 6061-T6 | 138.6 | 9.9 | 2.44 |
| Warren | 3.0 | Aluminum 6061-T6 | 148.7 | 8.2 | 2.07 |
| Warren | 2.0 | Steel A500 Gr. C | 151.6 | 7.0 | 2.12 |
| Pratt | 2.5 | Steel A500 Gr. C | 170.9 | 4.3 | 3.49 |
| Howe | 2.5 | Steel A500 Gr. C | 171.2 | 6.3 | 2.91 |
| Warren | 2.5 | Steel A500 Gr. C | 187.4 | 5.0 | 2.63 |
| Pratt | 3.0 | Steel A500 Gr. C | 194.9 | 3.4 | 2.91 |
| Howe | 3.0 | Steel A500 Gr. C | 209.2 | 5.0 | 2.89 |
| Warren | 3.0 | Steel A500 Gr. C | 209.9 | 4.1 | 2.15 |

**What I learned:** at these load levels, a *shorter* truss is lighter. Chord forces do drop with height, but the
verticals and diagonals get longer, and their size is set by slenderness and buckling, which depend on length. The
Pratt beats the Howe because its long diagonals are in tension. The Warren loses because all 12 of its diagonals are
long (2.24–3.16 m) and half of them are in compression.

## Final design and engineering recommendations

![Final design]({{ "/assets/images/truss-bridge/final-design.png" | relative_url }})

**Final design:** two 12 m, 6-panel, 2.0 m tall Pratt pony trusses in 6061-T6 aluminum round tube:

- Top chord + end posts: 2.5" OD × 0.125" wall (63.5 × 3.18 mm)
- Bottom chord: 1" OD × 0.065" wall (25.4 × 1.65 mm)
- Verticals and diagonals: 1.25" OD × 0.065" wall (31.8 × 1.65 mm)
- Minimum FS = 2.28, midspan deflection = 14.3 mm, **mass = 70.3 kg**

**Recommendations / limitations:**

1. **Uneven crowds.** The specification only asks for a uniform load. I also checked a crowd standing on only one half of
   the span, which reverses the force in some web members. In that case vertical L4U4 and diagonal U2L3 go into
   compression with FS ≈ 1.55 and 1.79. I recommend **upsizing all verticals and diagonals to 1.75" × 0.065"**. That
   costs about 7.6 kg more for the bridge and brings every member above FS = 2 for half-span loading too.
2. **Lateral stability of the top chord.** A pony truss has no overhead bracing, so the floor beams should be rigidly
   connected to the verticals with knee braces (U-frames), as shown in the end view, to keep the compression chord from
   buckling sideways. Add lateral bracing under the deck as well, to resist wind.
3. **Connections.** Use bolted gusset plates instead of welds. Welding 6061-T6 cuts its strength by roughly half near the
   weld, which would invalidate the σ<sub>y</sub> = 276 MPa used here.
4. **Next steps.** Add the deck and floor-beam weight, check fatigue and vibration (pedestrian bridges should avoid
   natural frequencies near walking pace, about 2 Hz), and apply code load factors.

## Code

The full analysis is in [`truss.py`]({{ "/assets/code/truss-bridge/truss.py" | relative_url }}): it builds the geometry,
solves the method of joints, runs the unit-load deflection and the sizing loop.
[`figures.py`]({{ "/assets/code/truss-bridge/figures.py" | relative_url }}) makes the figures and
[`verify.py`]({{ "/assets/code/truss-bridge/verify.py" | relative_url }}) runs the independent stiffness-method check.

## AI usage disclosure

This project was completed with substantial help from Claude (Anthropic), an AI assistant, as the assignment requires
me to document.

- **Prompts used:** I uploaded the assignment PDF with the message "I need to do this for my statics class". When asked how
  much help I wanted, I chose "Full worked design".
- **Output:** Claude wrote the Python analysis (geometry, method-of-joints solver, unit-load deflection, member sizing,
  design sweep), produced all figures, and drafted this page.
- **Iteration:** The first aluminum result (54.5 kg) used a very thin-walled top chord. Adding a local-buckling (D/t) limit
  raised the mass to 70.3 kg. A partial-span load case was also run and led to recommendation 1.
- **Verification:** Member forces and deflection were checked against an independent direct-stiffness solution (they agree
  to within rounding). Reactions, the joint L0 forces, and the midspan chord forces were checked by hand (shown above).
  *[Add your own verification steps here: for example, redo the joint L0 and section calculations yourself and re-derive one
  unit-load term.]*
