---
name: cinema-4d-redshift-shadow-catcher
title: "Matte overrides, shadow catching and alpha"
description: "Keep contact shadows from a receiver while controlling its camera visibility and reflection behavior."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Shadow Catcher", "Redshift", "Receiver", "Matte", "Shadow"]
sources:
  - title: "Redshift · Matte Options"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Matte+Options.html"
  - title: "Redshift · Matte Shadow Catcher"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Matte+Shadow+Catcher.html"
  - title: "Redshift · Redshift C4D Light"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Redshift_C4D_Light.html"
---

# Matte overrides, shadow catching and alpha

Keep contact shadows from a receiver while controlling its camera visibility and reflection behavior.

- Right-click the receiving mesh and choose **Render Tags → Redshift Object**, then open **Matte**. Enable Override and Matte. The override can also affect children, so place it on the intended branch.

- Use **Show Background** to reveal the environment in the receiver’s place. For a transparent receiver set Matte Alpha to 0. **Apply to Secondary Rays** extends the matte to reflection, refraction and GI.

![Receiver (RS Object) → Matte (Enable override) → Shadow (Affects Alpha)](./assets/controls.svg)

- Under **Shadow** enable shadow catching and **Affects Alpha**. Use Transparency for shadow opacity and Color for tint. Inspect the alpha channel separately from the visible background.

- The separate **Matte Shadow Catcher** shader can combine a camera projection with shadows. For that shader enable **Matte Shadow Illuminator** on the contributing light. Use the light’s Contribution section for this switch.
