---
name: cinema-4d-soft-body-poles
title: "Soft Body poles, flexibility and rest lengths"
description: "Internal distance constraints hold a soft body’s shape while its surface bends and stretches."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Soft Body", "Surface", "Poles", "Target Length"]
sources:
  - title: "Cinema 4D 2026 · Cloth tag · Soft Body"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_PBD_STRUT_SOFTBODY_GROUP.html"
  - title: "Cinema 4D 2026 · Cloth tag · Surface"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_PBD_SETTINGS_GROUP.html"
---

# Soft Body poles, flexibility and rest lengths

Internal distance constraints hold a soft body’s shape while its surface bends and stretches.

- Use **Simulation Tags → Soft Body** or enable Soft Body on a Cloth tag. Turn on **Draw** to inspect poles linking separated points across the mesh.

- Under **Create** limit pole lengths and set **Max Poles Per Point**. Refresh after changing the mesh. Short limits can leave thick regions without support.

![Surface (Bendiness) · Poles (Max per point) · Target Length (100% = Rest)](./assets/controls.svg)

- Raise **Softness** to let poles yield under load. For folds on an otherwise stable shape raise **Surface → Bendiness** separately. Map either setting to localize compliance.

- Soft Body **Target Length** scales pole rest lengths. Surface Target Length scales surface edges. Values below 100% contract the corresponding network. **Poles Tearing** releases internal supports under strain.
