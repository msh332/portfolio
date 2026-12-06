---
layout: project
title: Pedestrian Truss Bridge Design
description: ENGRD 2020 portfolio problem. A lightweight 12 m aluminum truss footbridge
technologies:
  - Statics
  - Python
featured: true
image: /assets/images/truss-bridge/final-design.png
imagealt: Elevation of a 12 meter truss with a red top chord, blue bottom chord, green verticals and orange diagonals
---

<script>window.MathJax = { tex: { inlineMath: [['\\(', '\\)']] } };</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js" async></script>

## Summary

The goal was to design the two trusses for a 12 m pedestrian bridge using as little material as possible.
My final design is a **truss with verticals and diagonals, 2 m tall, made of aluminum tubes**. Both trusses together weigh **70.3 kg**.

| Requirement | Required | My design |
|---|---|---|
| Span | 12 m | 12 m (6 panels × 2 m) |
| Height | 2–3 m | 2 m |
| Width | 2 m | 2 m |
| Load | 30 kN | 15 kN per truss + self-weight |
| Factor of safety | ≥ 2.0 | **2.28** (lowest member) |
| Deflection | ≤ 25 mm | **14.3 mm** |
| Mass | as low as possible | **70.3 kg** |

## Truss geometry

I compared two truss layouts.

![Concept sketches]({{ "/assets/images/truss-bridge/concepts.png" | relative_url }})

<!-- HW-1 initial sketches: handwritten scan goes here -->

I chose **Truss A**. Its diagonals slope down toward the middle, so they are in **tension**. The long members can't buckle and can be thin. In Truss B, half of the long diagonals are in compression.

- 6 panels of 2 m, so the diagonals are at 45°
- Pin support at L0, roller at L6
- **Rigidity check:** m + r = 21 + 3 = 24 = 2j (j = 12), so the truss is statically determinate and rigid

![Dimensioned drawing]({{ "/assets/images/truss-bridge/dimensioned-drawing.png" | relative_url }})

## Loads and reactions

The 30 kN load is split evenly between the two trusses, so each truss carries **15 kN = 1.25 kN/m**.
The deck passes this load to the bottom joints: **2.5 kN** at each inner joint and **1.25 kN** at each end joint.
The weight of the members is added at their end joints.

<!-- HW-2 global FBD + reactions: handwritten scan goes here -->

![Global FBD]({{ "/assets/images/truss-bridge/fbd-global.png" | relative_url }})

Because the truss and loads are symmetric: $$A_x = 0$$ and $$A_y = B_y = 7.67$$ kN
(7.5 kN from pedestrians plus 0.17 kN from self-weight).

## Member forces

I used the method of joints, starting at L0, and checked the middle of the truss with the method of sections.

<!-- HW-3 joint L0 + U1 FBDs and equilibrium: handwritten scan goes here -->

![Joint FBDs]({{ "/assets/images/truss-bridge/fbd-joints.png" | relative_url }})

<!-- HW-4 method of sections: handwritten scan goes here -->

I then solved all 21 members with a short Python script. Tension is positive.

![Member forces]({{ "/assets/images/truss-bridge/member-forces.png" | relative_url }})

The bottom chord and diagonals are in tension. The top chord, end posts and most verticals are in compression.
The largest force is 11.5 kN in the middle of the top chord.

## Material and member sizes

**Material: 6061-T6 aluminum** (E = 68.9 GPa, σ<sub>y</sub> = 276 MPa, ρ = 2700 kg/m³).
Aluminum is about one third as dense as steel. I compared both, and the aluminum truss was almost half the weight.

**Shape: round tubes.** A tube is equally stiff in every direction, which makes it good against buckling.

**Checks for every member (FS = 2):**

1. **Tension members:** $$\sigma = N/A \le \sigma_y/2$$
2. **Compression members:** $$\lvert N \rvert \le P_{cr}/2$$, with Euler buckling $$P_{cr} = \pi^2 EI/L^2$$
3. **Thin walls:** the tube wall can't be too thin, or it crumples locally ($$D/t \le 27.5$$)

<!-- HW-5 stress and buckling checks: handwritten scan goes here -->

Results for one half of the truss (the other half is the mirror image):

| Member | Force (kN) | Tube | Check | FS |
|---|---|---|---|---|
| L0L1 | +6.40 (T) | 25.4 × 1.65 mm | yield | 5.31 |
| L1L2 | +6.40 (T) | 25.4 × 1.65 mm | yield | 5.31 |
| L2L3 | +10.23 (T) | 25.4 × 1.65 mm | yield | 3.32 |
| U1U2 | -10.23 (C) | 63.5 × 3.18 mm | buckling | 4.56 |
| U2U3 | -11.51 (C) | 63.5 × 3.18 mm | buckling | 4.05 |
| L0U1 | -9.05 (C) | 63.5 × 3.18 mm | buckling | 2.58 |
| L1U1 | +2.51 (T) | 31.8 × 1.65 mm | yield | 17.16 |
| L2U2 | -1.32 (C) | 31.8 × 1.65 mm | buckling | 2.28 |
| L3U3 | ≈ 0 | 31.8 × 1.65 mm | buckling | ≫ 10 |
| U1L2 | +5.43 (T) | 31.8 × 1.65 mm | yield | 7.94 |
| U2L3 | +1.81 (T) | 31.8 × 1.65 mm | yield | 23.82 |

Every member meets FS ≥ 2. The critical member is vertical L2U2, at FS = 2.28.
It carries only 1.3 kN, but it is long and thin, so buckling controls.

## Deflection (unit-load method)

To find the deflection at the middle joint L3, I applied a 1 N load there and found the force *n* in every member.
Then:

$$\delta = \sum \frac{N\, n\, L}{A\, E}$$

<!-- HW-6 unit-load hand calc: handwritten scan goes here -->

![Unit-load forces]({{ "/assets/images/truss-bridge/unit-load-forces.png" | relative_url }})

| Members | n | N·n·L/(AE) (mm) |
|---|---|---|
| L0L1, L1L2 (×2 sides) | +0.5 | 3.01 |
| L2L3, L3L4 | +1 | 4.82 |
| U1U2, U4U5 | -1 | 0.99 |
| U2U3, U3U4 | -1.5 | 1.67 |
| End posts L0U1, L6U5 | -0.707 | 0.87 |
| Verticals L2U2, L4U4 | -0.5 | 0.25 |
| Diagonals U1L2, L4U5 | +0.707 | 2.02 |
| Diagonals U2L3, L3U4 | +0.707 | 0.67 |
| Verticals L1U1, L3U3, L5U5 | 0 | 0 |
| **Total** | | **14.3** |

**Midspan deflection = 14.3 mm, below the 25 mm limit ✓**

![Deflected shape]({{ "/assets/images/truss-bridge/deflected-shape.png" | relative_url }})

## Mass

Mass = ρ × A × length for each group of members.

<!-- HW-7 mass calc: handwritten scan goes here -->

| Group | Tube | Length (m) | Mass (kg) |
|---|---|---|---|
| Top chord + end posts | 63.5 × 3.18 mm | 13.66 | 22.2 |
| Bottom chord | 25.4 × 1.65 mm | 12.00 | 4.0 |
| Verticals | 31.8 × 1.65 mm | 10.00 | 4.2 |
| Diagonals | 31.8 × 1.65 mm | 11.31 | 4.8 |
| **One truss** | | 46.97 | **35.2** |
| **Both trusses** | | | **70.3** |

## Design iterations

| # | Design | Mass (kg) | Deflection (mm) |
|---|---|---|---|
| 1 | Truss A in steel, h = 2.5 m (first guess) | 170.9 | 4.3 |
| 2 | Same truss in aluminum | 80.6 | 9.9 |
| 3 | **Truss A in aluminum, h = 2.0 m (final)** | **70.3** | 14.3 |
| – | Truss B in aluminum, h = 2.0 m | 109.3 | 14.0 |

- **Iteration 1 → 2:** Switching from steel to aluminum cut the weight in half. The forces are small, so member sizes were set
  by buckling and minimum sizes, not strength, and the lighter material won.
- **Iteration 2 → 3:** Making the truss shorter (2.5 m → 2 m) made it lighter. The verticals and diagonals got shorter, so they
  needed less material to avoid buckling.
- Truss B was heavier because half of its long diagonals are in compression.

![Iteration comparison]({{ "/assets/images/truss-bridge/iterations.png" | relative_url }})

## Final design

![Final design]({{ "/assets/images/truss-bridge/final-design.png" | relative_url }})

Two 12 m trusses (Truss A), 2 m tall, in 6061-T6 aluminum tubes:

- **Top chord and end posts:** 2.5" × 0.125" tube
- **Bottom chord:** 1" × 0.065" tube
- **Verticals and diagonals:** 1.25" × 0.065" tube

The design meets every requirement: lowest FS = 2.28, deflection = 14.3 mm, mass = 70.3 kg.

**Recommendations**

- If a crowd stands on only half the bridge, a few verticals and diagonals switch to compression. Upsizing all verticals and
  diagonals to 1.75" × 0.065" keeps FS ≥ 2 for that case and adds only 7.6 kg.
- Add bracing between the two trusses to keep the top chords from buckling sideways.
- Use bolted connections, because welding weakens 6061-T6 aluminum.

## Code

[`truss.py`]({{ "/assets/code/truss-bridge/truss.py" | relative_url }}) solves the member forces, the deflection and the member sizes.
[`figures.py`]({{ "/assets/code/truss-bridge/figures.py" | relative_url }}) makes the figures.
[`verify.py`]({{ "/assets/code/truss-bridge/verify.py" | relative_url }}) checks the results with a second method.
