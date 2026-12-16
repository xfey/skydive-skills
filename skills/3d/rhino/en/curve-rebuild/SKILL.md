---
name: rhino-curve-rebuild
title: "Rebuilding curves by point count or tolerance"
description: "Balance curve simplicity against deviation using uniform or adaptive point placement."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Rebuild", "RebuildCrvNonUniform", "FitCrv"]
sources:
  - title: "McNeel · Rhino 8 · Rebuild"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/rebuild.htm"
  - title: "McNeel · Rhino 8 · FitCrv"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/fitcrv.htm"
---

# Rebuilding curves by point count or tolerance

A fixed point count controls editability. A fitting tolerance controls how closely a replacement tracks the source.

- Choose **Edit → Rebuild** (`_Rebuild`). Set **Point count** and **Degree** together. For a nonperiodic curve with simple interior knots, 8 points at degree 3 give 5 spans.

- Use **Preview** and read **Maximum deviation**. Raise the count where the error exceeds the allowed change. Preserve end tangents when adjoining geometry depends on them.

![Rebuilding curves by point count or tolerance · Rebuild / FitCrv](./assets/controls.svg)

- For **RebuildCrvNonUniform** (`_RebuildCrvNonUniform`) specify requested tolerance and maximum points. Inspect the achieved fit if the point limit binds.

- **Refit to Tolerance** (`_FitCrv`) fits a non-rational curve with tighter knot spacing in bends. Set the degree and fit tolerance, and keep **DeleteInput** off to compare.
