---
name: cinema-4d-uv-density-pack
title: "Texel density and UV packing scale"
description: "Set pixels per surface length before choosing whether packing can rescale the islands."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Get Texel Density", "Set Texel Density", "UV Packing"]
sources:
  - title: "Cinema 4D 2026 · Get Texel Density"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/UV_Get_Texel_Density.html"
  - title: "Cinema 4D 2026 · Set Texel Density (Selected)"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/UV_Set_Texel_Density.html"
  - title: "Cinema 4D 2026 · UV Packing · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLUVPACKING-MDATA_MAINGROUP.html"
---

# Texel density and UV packing scale

Set pixels per surface length before choosing whether packing can rescale the islands.

- In **UV Edit** enter the target tile resolution above the UV Editor. Select a reference region and use **Get Texel Density** to populate TD, or enter the intended density directly.

- Use **Set Texel Density (Selected)** on complete islands. A 20 cm edge at 10 px/cm needs 200 pixels, about 9.77% of a 2048 px tile width.

![Get Texel Density (Reference) → Set Texel Density (10 px per cm) → UV Packing (Gap 8 px)](./assets/controls.svg)

- In **UV Packing → Scaling** choose Preserve to retain existing sizes, Texel Density to enforce TD or Auto + Fit to fill the available space. Preserve Orientation for directional textures.

- Set **Gap Size** in pixels at the output resolution. Eight pixels at 2048 become four at 1024. If the islands no longer fit, use more tiles or reduce TD explicitly.
