---
name: unity-particle-modules
title: "Particle emission, lifetime curves and Sub Emitters"
description: "Budget live particles, shape size over normalized age and chain event-driven bursts."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Particle System", "Emission", "Curves", "Sub Emitters"]
sources:
  - title: "Unity 6 · Emission module reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/PartSysEmissionModule.html"
  - title: "Unity 6 · Sub Emitters module reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/PartSysSubEmitModule.html"
---

# Particle emission, lifetime curves and Sub Emitters

**GameObject → Effects → Particle System**

Budget live particles, shape size over normalized age and chain event-driven bursts.

- In the main module set **Start Lifetime**, **Start Speed** and **Simulation Space**. Local follows emitter motion, World leaves emitted particles in world space.

- **Emission → Rate over Time** counts particles per second. At 30/s and a constant 2 s lifetime expect about 60 live particles before **Max Particles** limits them.

- **Rate over Distance** responds to travel. Add **Bursts** for discrete counts at set times, then adjust Cycles, Interval and Probability.

![Emission 30 per second · Size Age 0 → 1 · Death Child burst](./assets/controls.svg)

- Enable **Size over Lifetime** and choose Curve from the value menu. Horizontal 0–1 spans birth to death. Vertical values multiply Start Size.

- **Random Between Two Curves** varies particles within an envelope. Use **Color over Lifetime** gradient alpha keys to fade independently.

- In **Sub Emitters → +** assign a child system and select Birth, Collision or Death. Use a child burst for Death and choose inherited color or size.
