---
name: cinema-4d-redshift-ocio
title: "OCIO, ACEScg and linear EXR handoff"
description: "Separate texture interpretation, linear shading and the transform used to view the render."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["OCIO", "ACEScg", "Redshift", "Input", "Render Space", "View"]
sources:
  - title: "Cinema 4D 2026 · OCIO Color Management Basics"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OCIO_OVERVIEW_PAGE.html"
  - title: "Redshift · Color Management - OCIO ACES"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Color+Management+-+OCIO+ACES.html"
  - title: "Redshift · Texture Sampler"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Texture+Sampler.html"
---

# OCIO, ACEScg and linear EXR handoff

Separate texture interpretation, linear shading and the transform used to view the render.

- Open **Project Settings → Color Management** with **⌘D** (Windows **Ctrl+D**). Use OpenColorIO and select a configuration providing ACEScg. In Redshift color management use the same config and render space.

- In **Texture → Color Space** assign sRGB to color images encoded as sRGB. Roughness, masks, normals and height need Raw so a stored 0.5 stays 0.5.

![Input (sRGB · Raw) → Render Space (ACEScg) → View (Display transform)](./assets/controls.svg)

- Tag HDR lighting by its source primaries, often scene-linear Rec.709-sRGB. An EXR extension alone does not identify ACEScg. Preview through the intended Display and View in Render View.

- Save compositing EXRs as scene-linear ACEScg without baking a display look. In the compositor interpret them as ACEScg and apply the same view once. Treat depth and ID channels as data.
