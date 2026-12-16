---
name: rhino-curve-construction
title: "Control points, interpolation and curve degree"
description: "Choose whether picks define a control polygon or points the curve must pass through."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Curve", "InterpCrv", "PointsOn", "Control Points", "Interpolate Points"]
sources:
  - title: "McNeel · Rhino 8 · Curve"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/curve.htm"
  - title: "McNeel · Rhino 8 · PointsOn"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/pointson.htm"
---

# Control points, interpolation and curve degree

Under **Curve → Free-Form**, the two point-entry methods produce different editing structures.

- **Control Points** (`_Curve`) places the control polygon. For an ordinary open clamped curve, the first and last polygon segments give the end tangents.

- **Interpolate Points** (`_InterpCrv`) passes through the picks. Set **Degree=3** and **SubDFriendly=No** for **StartTangent** or **EndTangent** to constrain departure or arrival.

![Control points, interpolation and curve degree · Control Points / Interpolate Points](./assets/controls.svg)

- For `_Curve`, **Degree** 1 gives straight spans, 2 quadratic, 3 cubic and 5 quintic. Degree p needs at least p + 1 control points. A higher degree increases how many neighboring points influence a span.

- For interpolation, **Knots → Uniform** assigns equal parameter steps. **Chord** uses distances, **SqrtChrd** their square roots. Turn on **PointsOn** (`_PointsOn`) to edit the resulting control polygon.
