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
My final design is a **truss with verticals and diagonals, 2 m tall, made of aluminum tubes**. Both trusses together weigh **33.7 kg**.

| Requirement | Required | My design |
|---|---|---|
| Span | 12 m | 12 m (6 panels × 2 m) |
| Height | 2–3 m | 2 m |
| Width | 2 m | 2 m |
| Load | 30 kN | 15 kN per truss + self-weight |
| Factor of safety | ≥ 2.0 | **3.36** (lowest member) |
| Deflection | ≤ 25 mm | **24.9 mm** |
| Mass | as low as possible | **33.7 kg** |

## Truss geometry

I compared two truss layouts.

![Concept sketches]({{ "/assets/images/truss-bridge/concepts.png" | relative_url }})

![Handwritten initial sketches and rigidity check]({{ "/assets/images/truss-bridge/hw1-geometry.jpg" | relative_url }})

I chose **Truss A**. Its diagonals slope down toward the middle, so they are in **tension**, and it came out lighter than Truss B in my comparison.

- 6 panels of 2 m, so the diagonals are at 45°
- Pin support at L0, roller at L6
- **Rigidity check:** m + r = 21 + 3 = 24 = 2j (j = 12), so the truss is statically determinate and rigid

![Dimensioned drawing]({{ "/assets/images/truss-bridge/dimensioned-drawing.png" | relative_url }})

## Loads and reactions

The 30 kN load is split evenly between the two trusses, so each truss carries **15 kN = 1.25 kN/m**.
The deck passes this load to the bottom joints: **2.5 kN** at each inner joint and **1.25 kN** at each end joint.
The weight of the members is added at their end joints.

![Handwritten free-body diagram and support reactions]({{ "/assets/images/truss-bridge/hw2-loads.jpg" | relative_url }})

![Global FBD]({{ "/assets/images/truss-bridge/fbd-global.png" | relative_url }})

Because the truss and loads are symmetric: $$A_x = 0$$ and $$A_y = B_y = 7.58$$ kN
(7.5 kN from pedestrians plus 0.08 kN from self-weight).

## Member forces

I used the method of joints, starting at L0, and checked the middle of the truss with the method of sections.

![Handwritten method of joints at L0, L1 and U1]({{ "/assets/images/truss-bridge/hw3-joints.jpg" | relative_url }})

![Joint FBDs]({{ "/assets/images/truss-bridge/fbd-joints.png" | relative_url }})

![Handwritten method of sections at midspan]({{ "/assets/images/truss-bridge/hw4-sections.jpg" | relative_url }})

I then solved all 21 members with a short Python script. Tension is positive.

![Member forces]({{ "/assets/images/truss-bridge/member-forces.png" | relative_url }})

The bottom chord and diagonals are in tension. The top chord, end posts and most verticals are in compression.
The largest force is 11.4 kN in the middle of the top chord.

## Material and member sizes

**Material: 6061-T6 aluminum** (E = 68.9 GPa, σ<sub>y</sub> = 276 MPa, ρ = 2700 kg/m³).
Aluminum is about one third as dense as steel. I compared both, and the aluminum truss was about one third the weight.

**Shape: round tubes.** They are light, come in standard sizes, and are easy to connect.

**Stress check for every member (FS = 2):**

$$\sigma = \frac{\lvert N \rvert}{A} \le \frac{\sigma_y}{2} = 138 \text{ MPa}$$

The forces are small, so even the smallest standard tube (1" × 0.065", A = 123 mm²) passes with room to spare.
What set the final size was **deflection** (see below): with every member at the smallest tube, the truss sagged 28.4 mm,
over the 25 mm limit. Making the top chord one size bigger (1.25" × 0.065") brought it down to 24.9 mm.

![Handwritten stress checks]({{ "/assets/images/truss-bridge/hw5-stress.jpg" | relative_url }})

Results for one half of the truss (the other half is the mirror image):

| Member | Force (kN) | Tube | Stress (MPa) | FS |
|---|---|---|---|---|
| L0L1 | 6.32 (T) | 25.4 × 1.65 mm | 51.3 | 5.38 |
| L1L2 | 6.32 (T) | 25.4 × 1.65 mm | 51.3 | 5.38 |
| L2L3 | 10.12 (T) | 25.4 × 1.65 mm | 82.2 | 3.36 |
| U1U2 | 10.12 (C) | 31.8 × 1.65 mm | 64.8 | 4.26 |
| U2U3 | 11.38 (C) | 31.8 × 1.65 mm | 72.9 | 3.78 |
| L0U1 | 8.94 (C) | 31.8 × 1.65 mm | 57.3 | 4.82 |
| L1U1 | 2.51 (T) | 25.4 × 1.65 mm | 20.4 | 13.55 |
| L2U2 | 1.28 (C) | 25.4 × 1.65 mm | 10.4 | 26.53 |
| L3U3 | 0 | 25.4 × 1.65 mm | 0.1 | ≫ 10 |
| U1L2 | 5.37 (T) | 25.4 × 1.65 mm | 43.6 | 6.33 |
| U2L3 | 1.79 (T) | 25.4 × 1.65 mm | 14.5 | 19.00 |

Every member meets FS ≥ 2. The highest stress is in bottom chord L2L3:
σ = 10,119 N / 123.2 mm² = 82.2 MPa, so FS = 3.36.

## Deflection (unit-load method)

To find the deflection at the middle joint L3, I applied a 1 N load there and found the force *n* in every member.
Then:

$$\delta = \sum \frac{N\, n\, L}{A\, E}$$

![Handwritten unit-load deflection calculation]({{ "/assets/images/truss-bridge/hw6-deflection.jpg" | relative_url }})

![Unit-load forces]({{ "/assets/images/truss-bridge/unit-load-forces.png" | relative_url }})

| Members | n | N·n·L/(AE) (mm) |
|---|---|---|
| L0L1, L1L2 (×2 sides) | +0.5 | 2.98 |
| L2L3, L3L4 | +1 | 4.77 |
| U1U2, U4U5 | -1 | 3.76 |
| U2U3, U3U4 | -1.5 | 6.35 |
| End posts L0U1, L6U5 | -0.707 | 3.33 |
| Verticals L2U2, L4U4 | -0.5 | 0.30 |
| Diagonals U1L2, L4U5 | +0.707 | 2.53 |
| Diagonals U2L3, L3U4 | +0.707 | 0.84 |
| Verticals L1U1, L3U3, L5U5 | 0 | 0 |
| **Total** | | **24.9** |

**Midspan deflection = 24.9 mm, below the 25 mm limit ✓**

![Deflected shape]({{ "/assets/images/truss-bridge/deflected-shape.png" | relative_url }})

## Mass

Mass = ρ × A × length for each group of members.

![Handwritten mass calculation]({{ "/assets/images/truss-bridge/hw7-mass.jpg" | relative_url }})

| Group | Tube | Length (m) | Mass (kg) |
|---|---|---|---|
| Top chord + end posts | 31.8 × 1.65 mm | 13.66 | 5.8 |
| Bottom chord | 25.4 × 1.65 mm | 12.00 | 4.0 |
| Verticals | 25.4 × 1.65 mm | 10.00 | 3.3 |
| Diagonals | 25.4 × 1.65 mm | 11.31 | 3.8 |
| **One truss** | | 46.97 | **16.8** |
| **Both trusses** | | | **33.7** |

## Design iterations

| # | Design | Mass (kg) | Deflection (mm) |
|---|---|---|---|
| 1 | Truss A in steel, h = 2.5 m (first guess) | 100.0 | 7.3 |
| 2 | Same truss in aluminum | 34.4 | 20.6 |
| 3 | Aluminum, h = 2.0 m, all members 1" tube | 31.2 | 28.4 ✗ |
| 4 | **Same, top chord upsized to 1.25" (final)** | **33.7** | 24.9 |
| – | Truss B in aluminum, h = 2.0 m | 36.3 | 23.3 |

- **1 → 2:** Switching from steel to aluminum cut the weight to about a third. Every member was already the smallest tube,
  so the lighter material won.
- **2 → 3:** Making the truss shorter (2.5 m → 2 m) shortened the members, but the truss then sagged 28.4 mm, over the limit.
- **3 → 4:** Making only the top chord one size bigger fixed the deflection (24.9 mm) for 2.5 kg more.
- Truss B was heavier because it needed bigger members to stay under the deflection limit.

![Iteration comparison]({{ "/assets/images/truss-bridge/iterations.png" | relative_url }})

## Final design

![Final design]({{ "/assets/images/truss-bridge/final-design.png" | relative_url }})

Two 12 m trusses (Truss A), 2 m tall, in 6061-T6 aluminum tubes:

- **Top chord and end posts:** 1.25" × 0.065" tube
- **All other members:** 1" × 0.065" tube

The design meets every requirement: lowest FS = 3.36, deflection = 24.9 mm, mass = 33.7 kg.

**Recommendations**

- This design was checked for stress (yielding), as the assignment asks. A real bridge would also need a **buckling** check
  for the compression members (top chord and end posts). These thin tubes would need to be larger to pass it.
- If a crowd stands on only half the bridge, every member still has FS ≥ 5.
- Add bracing between the two trusses and use bolted connections, since welding weakens 6061-T6 aluminum.

## Code

[`truss.py`]({{ "/assets/code/truss-bridge/truss.py" | relative_url }}) solves the member forces, the deflection and the member sizes.
[`figures.py`]({{ "/assets/code/truss-bridge/figures.py" | relative_url }}) makes the figures.
[`verify.py`]({{ "/assets/code/truss-bridge/verify.py" | relative_url }}) checks the results with a second method.
