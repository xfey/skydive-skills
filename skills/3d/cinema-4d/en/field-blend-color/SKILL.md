---
name: cinema-4d-field-blend-color
title: "Field blending, Group Field and Color Remap"
description: "Combine scalar influence and color on separate channels, then share the result across effectors."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Fields", "Multiply", "Color Remap"]
sources:
  - title: "Cinema 4D 2026 · Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/58091.html"
  - title: "Cinema 4D 2026 · Layer Controls · Blending"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLBASE-ID_FIELDLAYER_BASICGROUP.html"
  - title: "Cinema 4D 2026 · Group Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FGROUP.html"
  - title: "Cinema 4D 2026 · Linear Field · Color Remap"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLINEAR-FIELD_GROUP_COLOR.html"
  - title: "Cinema 4D 2026 · Plain · Parameter"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEPLAIN-ID_MG_BASEEFFECTOR_GROUPPARAMETER.html"
---

# Field blending, Group Field and Color Remap

Combine scalar influence and color on separate channels, then share the result across effectors.

- In **Effector → Fields** put the base at the bottom. Add a mask above it. Enable the value channel and choose **Multiply** at full opacity to retain overlap.

- At inputs 0.8 and 0.5, Multiply yields 0.4, Max yields 0.8 and Add yields 1.3 before clamping. Reduce the upper layer’s opacity to mix back toward the lower result.

![Fields (Bottom → top) → Multiply (0.8 × 0.5 = 0.4) → Color Remap (Gradient)](./assets/controls.svg)

- In the field’s **Color Remap** choose Gradient and place stops along the value range. Enable the color channel and select **Parameter → Color Mode → Fields Color** on Plain.

- Build the layers inside a **Group Field** and drag that object into other lists. Each receiving list can blend the shared result with its own local mask.
