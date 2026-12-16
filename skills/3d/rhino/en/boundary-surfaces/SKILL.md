---
name: rhino-boundary-surfaces
title: "Boundary surfaces and revolved profiles"
description: "Choose planar trimming, edge interpolation or an axis-driven surface."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["PlanarSrf", "EdgeSrf", "Revolve", "RailRevolve"]
sources:
  - title: "McNeel · Rhino 8 · PlanarSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/planarsrf.htm"
  - title: "McNeel · Rhino 8 · EdgeSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/edgesrf.htm"
  - title: "McNeel · Rhino 8 · Revolve"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/revolve.htm"
  - title: "McNeel · Rhino 8 · RailRevolve"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/railrevolve.htm"
---

# Boundary surfaces and revolved profiles

The **Surface** menu separates boundaries that describe the entire perimeter from profiles that travel around an axis.

- **Planar Curves** (`_PlanarSrf`) accepts coplanar closed loops. A fully nested loop makes a hole. Partially overlapping loops produce separate faces.

- **Edge Curves** (`_EdgeSrf`) uses two to four curves. With three meeting edges the singular point lies opposite the first pick. Four edges give a natural four-sided UV layout.

![Boundary surfaces and revolved profiles · PlanarSrf / EdgeSrf / Revolve](./assets/controls.svg)

- **Revolve** (`_Revolve`) takes a profile then two axis points. Choose **FullCircle** or specify the start and sweep angles. Set output to surface or SubD.

- **Rail Revolve** (`_RailRevolve`) takes a profile, rail and axis. The rail varies radial scale. **ScaleHeight** scales along the axis about its origin for rails that vary in elevation.
