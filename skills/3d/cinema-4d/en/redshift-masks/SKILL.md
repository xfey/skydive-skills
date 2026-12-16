---
name: cinema-4d-redshift-masks
title: "Curvature, AO and procedural mask remapping"
description: "Generate an edge or cavity mask and control its range before mixing two surface responses."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Redshift", "Curvature", "Maxon Noise", "Ramp"]
sources:
  - title: "Redshift · Curvature"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Curvature.html"
  - title: "Redshift · Ambient Occlusion"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Ambient+Occlusion.html"
  - title: "Redshift · Maxon Noise"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Maxon+Noise.html"
  - title: "Redshift · Ramp"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Ramp.html"
  - title: "Redshift · Color Correct"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Color+Correct.html"
---

# Curvature, AO and procedural mask remapping

Generate an edge or cavity mask and control its range before mixing two surface responses.

- In the Redshift **Node Editor** press **C → Curvature**. Select Convex for protruding edges or Concave for recesses. Set Radius in scene units near the feature width. Raise samples for noisy edges.

- For shading from nearby geometry choose **Ambient Occlusion**. Max Distance limits the search. Consider Same Object Only excludes neighboring meshes. Invert the result for a white cavity mask.

![Curvature (Convex · Concave) → Maxon Noise (Scale + Octaves) → Ramp (Black → White)](./assets/controls.svg)

- Use **Maxon Noise** to vary a mask. Scale sets feature size, Octaves add finer frequencies and Seed changes the arrangement. Multiply a restrained noise range into the edge mask.

- Connect the scalar result to **Ramp → Alt Input** and choose the alternate source. Move black and white knots together for a sharper transition. Use Color Correct on the colored branch to adjust saturation separately.
