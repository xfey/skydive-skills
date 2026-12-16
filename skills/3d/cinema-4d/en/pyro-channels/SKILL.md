---
name: cinema-4d-pyro-channels
title: "Pyro emission, combustion and advection"
description: "Separate the grids a source injects from the solver settings that transport them."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Pyro", "Pyro Emitter", "Pyro Scene", "Pyro Output"]
sources:
  - title: "Cinema 4D 2026 · Pyro Emitter Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TPYRO-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Simulation Scene · Pyro Scene"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPBDSCENE-PBDSCENE_GROUP_PYROPROPERTIES.html"
  - title: "Cinema 4D 2026 · Pyro Output · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPYRO-ID_OBJECTPROPERTIES.html"
---

# Pyro emission, combustion and advection

Separate the grids a source injects from the solver settings that transport them.

- Add **Simulation Tags → Pyro Emitter** to the source. Enable Density for smoke. Set replaces the local channel target, Add injects more per step. Use an emission map to restrict the source.

- Enable Temperature for heat-driven buoyancy and Fuel for combustion. In **Pyro Scene → Fuel Combustion** compare ignition temperature with the emitted temperature. Fuel alone may remain unburned.

![Pyro Emitter (Fuel + Temperature) → Pyro Scene (Advection) → Pyro Output (Density + Velocity)](./assets/controls.svg)

- Choose Voxel Size relative to the thinnest emission region. Increase emitter Substeps if moving sources leave gaps. Solver Min and Max Substeps govern transport inside a frame.

- In **Advanced Settings → Advection**, Cubic retains sharper features than Linear at higher cost. Compare at the same voxel size. Use **Pyro Output** to expose only needed grids.
