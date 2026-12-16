---
name: fusion-sheet-metal-rules
title: "Sheet metal rules, K-factor and bend allowance"
description: "Relate thickness and inside radius to the neutral axis and developed length."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Sheet Metal Rules", "K-factor", "Bend radius"]
sources:
  - title: "Autodesk Fusion · Create sheet metal rules"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sheet-Metal/files/SM-CREATE-RULE.htm"
  - title: "Autodesk Fusion · Sheet metal rule reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sheet-Metal/files/SM-RULES-REF.htm"
---

# Sheet metal rules, K-factor and bend allowance

In **Design → Sheet Metal → Modify → Sheet Metal Rules Library**, copy a rule for a variant or edit the rule in the design.

- Set **Units**, **Thickness** t and inside **Bend radius** R. **Minimum gap** governs separation at seams and mitered corners.

- For **Linear** unfolding, **K-factor** is the neutral-axis distance from the inside surface divided by t. With t = 2 mm and K = 0.4 the axis lies 0.8 mm from the inside.

![Neutral axis through a 90° bend](./assets/controls.svg)

- Bend allowance is θ × (R + Kt), with θ the change in direction in radians. For R = 3 mm and the values above, a 90° bend contributes about 5.97 mm between tangent points.

- Add the straight tangent lengths to that arc. Set bend relief shape, width and depth separately for the cuts at bend ends.
