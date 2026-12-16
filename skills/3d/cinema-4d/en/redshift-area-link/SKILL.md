---
name: cinema-4d-redshift-area-link
title: "Area light spread, gobos and light linking"
description: "Control emitter size, beam direction and which objects receive illumination or cast shadows."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Redshift", "Area Shape", "Spread", "Project"]
sources:
  - title: "Redshift · Redshift C4D Light"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Redshift_C4D_Light.html"
  - title: "Redshift · Light And Shadow Linking"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Light+And+Shadow+Linking.html"
---

# Area light spread, gobos and light linking

Control emitter size, beam direction and which objects receive illumination or cast shadows.

- Choose **⇧C → Area Light** with Redshift active. In **Object → Shape** select Rectangle or Disc. Increasing apparent size softens shadows. Exposure +1 EV doubles the light contribution at fixed intensity.

- Lower **Spread** from 1 toward 0 to concentrate the beam along the normal. A small Spread narrows spill even on a large emitter. It does not produce perfectly parallel rays.

![Area Shape (Rectangle · Disc) · Spread (1 → 0) · Project (Include · Exclude)](./assets/controls.svg)

- For a gobo choose **Spot** and load a monochrome image in the light’s Color texture. Adjust cone coverage. **Softness Affects Gobo** couples the projected pattern’s softness to shadow softness.

- In the light’s **Project** tab drag objects into the list. Include limits illumination to listed objects, Exclude removes them. Toggle the shadow link separately to preserve lighting while changing who casts shadows.
