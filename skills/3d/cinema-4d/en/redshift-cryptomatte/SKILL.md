---
name: cinema-4d-redshift-cryptomatte
title: "Cryptomatte names, Puzzle Matte IDs and Z-depth"
description: "Choose name-based selection, explicit RGB coverage or numerical distance for compositing."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["AOV", "Redshift", "Cryptomatte", "Puzzle Matte", "Depth"]
sources:
  - title: "Redshift · Cryptomatte"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Cryptomatte.html"
  - title: "Redshift · Integrated AOVs"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Integrated+AOVs.html"
  - title: "Redshift · Intro to AOVs"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Intro+to+AOVs.html"
---

# Cryptomatte names, Puzzle Matte IDs and Z-depth

Choose name-based selection, explicit RGB coverage or numerical distance for compositing.

- In **Redshift AOV Manager** add two Cryptomatte AOVs with unique names. Set **ID Type** to Node Name for object masks and Material Name for material masks. Avoid ambiguous duplicate names.

- Enable **Direct Output** to OpenEXR and retain metadata. Cinema 4D Multi-Pass alone can display the false colors but loses the required picking data. Use a Cryptomatte reader to select names.

![Cryptomatte (Direct Output) · Puzzle Matte (R 1 · G 2 · B 3) · Depth (Z → 0 … 1)](./assets/controls.svg)

- For **Puzzle Matte** choose Object ID or Material ID and assign matching values to Red, Green and Blue. IDs 1, 2 and 3 yield three separate coverage masks. Add a pass for more groups.

- Add **Depth** for Z distance in the red channel. Preserve floating-point world values for depth effects. Use **Z Normalize** with explicit near and far values for a 0–1 mask. Bypass display transforms.
