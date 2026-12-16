---
name: rhino-curvature-draft
title: "Curvature ranges and draft-angle thresholds"
description: "Read principal bending and signed draft against a defined pull direction."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["CurvatureAnalysis", "DraftAngleAnalysis", "Gaussian", "Mean", "Radius"]
sources:
  - title: "McNeel · Rhino 8 · Curvature"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/curvature.htm"
  - title: "McNeel · Rhino 8 · DraftAngleAnalysis"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/draftangleanalysis.htm"
---

# Curvature ranges and draft-angle thresholds

In **Analyze → Surface**, false colors depend on the chosen measure and its numerical range.

- Use **Curvature Analysis** (`_CurvatureAnalysis`). For principal curvatures k₁ and k₂, **Gaussian** is k₁k₂. Positive indicates same-sign bending, negative a saddle, zero at least one flat principal direction.

- **Mean** is (k₁ + k₂)/2. **Min radius** finds tighter bending, **Max radius** the flatter direction. Start with **Auto Range**, then keep fixed limits to compare surfaces.

![Curvature ranges and draft-angle thresholds · K > 0 / K < 0 / Draft](./assets/controls.svg)

- In **Draft Angle Analysis** (`_DraftAngleAnalysis`), set the pull direction by World Z, CPlane Z, view or two points. A wall parallel to the pull has zero draft.

- Set upper and lower limits, for example +2° and −2°. Above the upper value is blue, below the lower red, zero green. Extract draft curves at the thresholds for editable boundaries.
