---
name: cinema-4d-cloth-dresser-tear
title: "Dress-O-matic, seam setup and cloth tearing"
description: "Drape connected panels into a starting pose and restrict subsequent tearing with a map."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Cloth", "Seam Polys", "Dress-O-matic", "Cloth Tearing"]
sources:
  - title: "Cinema 4D 2026 · Cloth tag · Dresser"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_GROUP_DRESSING.html"
  - title: "Cinema 4D 2026 · Cloth tag · Surface"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_PBD_SETTINGS_GROUP.html"
  - title: "Cinema 4D 2026 · Modeling Clothes"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5954.html"
---

# Dress-O-matic, seam setup and cloth tearing

Drape connected panels into a starting pose and restrict subsequent tearing with a map.

- Bridge corresponding panel borders with a strip of polygons. Add a Cloth tag and a Collider tag to the fitting surface. Store the flat arrangement under **Dresser → Dress State → Set**.

- Select the bridging strip in Polygon mode and press **Seam Polys → Set**. Set Width to the desired final separation. Fix Points holds selected vertices in place while fitting.

![Seam Polys (Set) → Dress-O-matic (Width) → Cloth Tearing (Tear Past)](./assets/controls.svg)

- Run **Dress-O-matic**. Increase Steps for a more gradual closure. Store the fitted pose as Init State. Dress State still represents the original panels.

- In **Surface → Tearing** enable Cloth Tearing. **Tear Past** determines extension before rupture. Use its Map to lower resistance along the intended seam. Seam Polys alone only controls dressing.
