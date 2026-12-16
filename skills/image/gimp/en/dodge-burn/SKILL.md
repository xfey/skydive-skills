---
name: gimp-dodge-burn
title: "Dodge and Burn by tonal range"
description: "Build local brightness changes gradually and target a specific tonal band."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Dodge / Burn", "Burn", "Soft brush", "Dodge", "Paint & Type"]
sources:
  - title: "GIMP 3.0 — Dodge/Burn"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-dodge-burn.html"
  - title: "GIMP 3.0 — Layer Modes"
    url: "https://docs.gimp.org/3.0/en/gimp-concepts-layer-modes.html"
---

# Dodge and Burn by tonal range

Dodge lightens and Burn darkens. Repeated passes accumulate on the active drawable.

`Tools > Paint Tools > Dodge / Burn` · **Shift+D**

1. Duplicate the pixel layer for direct editing. Select a soft brush with a diameter larger than the transition.
2. Choose Shadows, Midtones or Highlights to bias the response toward that range.
3. Start near **5–10%** exposure. Move continuously and release between passes to judge accumulated strength.

![Burn · Soft brush · Dodge](./assets/diagram.svg)

4. Hold **Cmd** (Windows/Linux **Ctrl**) to switch temporarily between lightening and darkening.
5. For independent control add a transparent Soft light layer and paint white or black with a low-opacity Paintbrush. Adjust that layer’s opacity afterward.
