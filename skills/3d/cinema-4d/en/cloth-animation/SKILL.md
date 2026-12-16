---
name: cinema-4d-cloth-animation
title: "Cloth response, Mix Animation and Balloon pressure"
description: "Balance surface flexibility, animated targets and enclosed volume on a Cloth tag."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Cloth", "Surface", "Mix Animation", "Balloon"]
sources:
  - title: "Cinema 4D 2026 · Cloth tag · Surface"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_PBD_SETTINGS_GROUP.html"
  - title: "Cinema 4D 2026 · Cloth tag · Mix Animation"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_PBD_FOLLOW_ANIMATION_GROUP.html"
  - title: "Cinema 4D 2026 · Cloth tag · Balloon"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_PBD_BALLOON_GROUP.html"
---

# Cloth response, Mix Animation and Balloon pressure

Balance surface flexibility, animated targets and enclosed volume on a Cloth tag.

- Apply **Simulation Tags → Cloth** to a segmented mesh and Collider to contact surfaces. Under Surface, Bendiness controls folding and Stretchiness controls edge extension. Thickness provides collision clearance.

- Set **Target Length** below 100% to contract the rest lengths. Values above 100% introduce slack if boundaries stay fixed. Use a vertex map for local changes.

![Surface (Bendiness) · Mix Animation (With Pins) · Balloon (Overpressure ×2)](./assets/controls.svg)

- In **Mix Animation** choose With Pins for direct positional binding or With Force for a spring-like return. Map Influence or Strength to keep part of the mesh free.

- Enable **Balloon** on a closed mesh. Overpressure 1 preserves volume, 2 targets twice the volume. Increase Expansion Time for gradual inflation and allow sufficient stretch.
