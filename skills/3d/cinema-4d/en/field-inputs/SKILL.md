---
name: cinema-4d-field-inputs
title: "Random, Shader, spline, object and tag fields"
description: "Sample generated noise, a texture, nearby geometry or existing component data in the same Fields list."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Fields", "Random Field", "Spline", "Variable Tag"]
sources:
  - title: "Cinema 4D 2026 · Random Field · Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FRANDOM-ID_FIELDPROPERTIES.html"
  - title: "Cinema 4D 2026 · Shader Field · Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FSHADER-ID_FIELDPROPERTIES.html"
  - title: "Cinema 4D 2026 · Spline Field Layer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLSPLINE.html"
  - title: "Cinema 4D 2026 · Point Object Field Layer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLPOLYGONOBJECT.html"
  - title: "Cinema 4D 2026 · Variable Tag Field Layer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLWEIGHT.html"
---

# Random, Shader, spline, object and tag fields

Sample generated noise, a texture, nearby geometry or existing component data in the same Fields list.

- In an effector’s **Fields** menu choose Random Field. A fixed seed repeats a pattern. Choose Noise and increase Scale to correlate nearby samples over larger regions.

- Use **Shader Field** for a bitmap or procedural shader. Set the sampling coordinates and move the field independently of the clones. A gradient makes mapping direction apparent.

![Random Field (Noise scale) · Spline (Distance) · Variable Tag (Stored values)](./assets/controls.svg)

- Drag a spline into the list for distance along or around a curve. Drag a mesh for a Point Object layer. Choose point or surface sampling according to whether gaps between vertices should matter.

- Drag the **tag icon** of a Vertex Map, selection or MoGraph Weightmap for a Variable Tag layer. The object row alone supplies geometry. Change the stored weights to update every linked list.
