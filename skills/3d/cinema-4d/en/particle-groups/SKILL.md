---
name: cinema-4d-particle-groups
title: "Basic Emitter, Particle Groups and cache scope"
description: "Control birth rate, lifetime and which particles receive each modifier in Cinema 4D 2024.4 and later."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024.4–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Particles", "Basic Emitter", "Modifiers", "Cache Object"]
sources:
  - title: "Cinema 4D 2026 · Basic Emitter · Emission"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPSTANDARDEMITTER-FP_STANDARDEMITTER_SOURCE.html"
  - title: "Cinema 4D 2026 · Basic Emitter · Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPSTANDARDEMITTER-FP_EMITTER_ATTRIBUTES.html"
  - title: "Cinema 4D 2026 · Particle Modifiers"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFP_Modificators_Main.html"
  - title: "Cinema 4D 2026 · Particle Group · Cache"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPGROUP-SIMULATION_CACHE_GROUP.html"
---

# Basic Emitter, Particle Groups and cache scope

Control birth rate, lifetime and which particles receive each modifier in Cinema 4D 2024.4 and later.

- Use **⇧C → Basic Emitter**. In **Emission**, Shot releases Count at Start Frame, Continuous emits at Rate, Pulse alternates Duration and Gap. At 30 fps, 120 per second averages four births per frame.

- In **Properties** enable Limited lifetime. At a steady 120 births per second and two seconds of life, about 240 survive before collisions or removals. Variance spreads the expiry times.

![Basic Emitter (120 per second) → Modifiers (Child scope) → Cache Object (Alembic)](./assets/controls.svg)

- Assign the emitter’s Particle Group. Modifiers at scene root can affect all groups. Place a modifier under one group to restrict it. Several emitters may feed that group.

- On **Particle Group → Cache** set the Alembic path and choose Cache Object. Use Cache Scene for interacting groups. Enable the cache for scrubbing and motion blur.
