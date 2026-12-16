---
name: cinema-4d-particle-modifiers
title: "Particle Data Mapper, Collide and Kill"
description: "Map one particle property onto another and route contacts to a new group for separate processing."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024.4–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Particles", "Data Mapper", "Collide", "Kill"]
sources:
  - title: "Cinema 4D 2026 · Data Mapper · Data Mapper"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPDATAMAPPER-FP_DATAMAPPER_GROUP.html"
  - title: "Cinema 4D 2026 · Collide · Collide"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPCOLLIDE-FP_COLLIDE_OBJECT_GROUP.html"
  - title: "Cinema 4D 2026 · Kill · Object"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPKILL-FP_KILL_OBJECT_GROUP.html"
  - title: "Cinema 4D 2026 · Particle Modifiers"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFP_Modificators_Main.html"
---

# Particle Data Mapper, Collide and Kill

Map one particle property onto another and route contacts to a new group for separate processing.

- Under a Particle Group insert **Data Mapper**. Set Source to Property, select Velocity and extract Length for a scalar speed. Choose Radius as Property Out.

- Map Lower and Upper In of 0 and 100 to output 1 and 3 cm. With a straight spline and full Mix, input 50 gives 2 cm. Clamp holds endpoints, Repeat cycles the range.

![Data Mapper (Speed → Radius) → Collide (Switch on Contact) → Kill (Chance)](./assets/controls.svg)

- In **Collide** choose simulation tags or specify colliding geometry. Bounce controls normal rebound, Dynamic Friction slows tangential motion. Increase Collision Iterations for multiple contacts.

- Enable **Switch on Contact** and assign a Target Group. Place **Kill** under that group and adjust Chance or restrict it with Fields. An unrestricted root-level Kill can remove particles before contact.
