---
name: cinema-4d-simulation-scene
title: "Simulation Scene scale, substeps and caching"
description: "Separate the solver’s length scale, time sampling and constraint convergence before baking interacting bodies."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Simulation Scene", "XPBD", "Frame", "Substeps", "Cache Scene"]
sources:
  - title: "Cinema 4D 2026 · The Simulation System"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Simulation.html"
  - title: "Cinema 4D 2026 · Simulation Scene · Scene"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPBDSCENE-PBDSCENE_GROUP_SCENEPROPERTIES.html"
  - title: "Cinema 4D 2026 · Simulation Scene · Simulation"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPBDSCENE-PBDSCENE_GROUP_XPBDPROPERTIES.html"
  - title: "Cinema 4D 2026 · Cloth tag · Cache"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-SIMULATION_CACHE_GROUP.html"
---

# Simulation Scene scale, substeps and caching

Separate the solver’s length scale, time sampling and constraint convergence before baking interacting bodies.

- Open **Project Settings → Simulation → Scene** with **⌘D** (Windows **Ctrl+D**). A separate Simulation Scene object has its own Elements and Forces. Keep interacting objects in one scene.

- Gravity acts along −Y. A Gravity object adds another acceleration. If extreme sizes cause instability, match **Scene Scale** to a typical body size, such as 100 cm for meter-sized meshes.

![Frame (1 ÷ 30 s) → Substeps (4 × 1⁄120 s) → Cache Scene (All interactions)](./assets/controls.svg)

- In **Simulation**, raise **Substeps** for fast contacts. At 30 fps and four steps the solver advances 1⁄120 s per step at normal speed. Increase **Iterations** for persistent stretch or joint drift.

- Return to the start and choose **Cache → Cache Scene** on a simulation tag. Cache Object isolates one result. Clear the scene cache after changing timing, topology or forces.
