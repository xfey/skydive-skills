---
name: cinema-4d-particle-flock
title: "Particle forces, Flock and Predator Prey"
description: "Combine external acceleration with neighbor steering and interactions between two groups."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024.4–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Particles", "Attractor", "Flock", "Predator Prey"]
sources:
  - title: "Cinema 4D 2026 · Flock · Flock"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPFLOCK-FP_FLOCK_OBJECT_GROUP.html"
  - title: "Cinema 4D 2026 · Predator Prey · Object"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPPREDATORPREY-FP_PREDATOR_PREY_OBJECT_GROUP.html"
  - title: "Cinema 4D 2026 · Forces"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5456.html"
  - title: "Cinema 4D 2026 · Field Force Object"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFIELDFORCE.html"
---

# Particle forces, Flock and Predator Prey

Combine external acceleration with neighbor steering and interactions between two groups.

- Choose **Simulate → Forces**. Gravity adds directional acceleration, Attractor pulls toward its origin and Turbulence varies the flow across space. Use **Field Force** for a direction sampled from fields.

- Place **Flock** under a Particle Group. Cohesion steers toward neighbors, Separation prevents crowding and Velocity Alignment matches travel direction. Give Separation a shorter radius than Cohesion.

![Attractor (Center) · Flock (Separation) · Predator Prey (Pursuit radius)](./assets/controls.svg)

- Set Maximum Speed before increasing Strength. A narrow Field of View excludes neighbors behind the particle. Maximum Checks limits the neighbor search cost.

- Add **Predator Prey** and link separate Predator and Prey groups. Set Pursuit and Flee radii independently. Contact Radius and Contact Behaviour decide when to convert or remove a particle.
