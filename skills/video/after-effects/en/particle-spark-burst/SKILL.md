---
name: after-effects-particle-spark-burst
title: "CC Particle World emission, physics and lifetime"
description: "Control birth rate independently of particle lifetime, producer volume and velocity."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["CC Particle World", "Birth Rate", "Producer", "particles"]
sources:
  - title: "Using simulation effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/simulation-effects.html"
  - title: "After Effects effect list"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/effects-and-animation-presets/effect-list.html"
  - title: "我要自学网 • AE2020 影视特效进阶教程，CC 粒子世界案例"
    url: "https://www.51zxw.net/List.aspx?cid=989"
---

# CC Particle World emission, physics and lifetime

CC Particle World ships with After Effects. Its controls use English names even in many localized installations.

1. Create a composition-sized solid with **Cmd+Y** (Windows **Ctrl+Y**). Apply `Effect > Simulation > CC Particle World`. Allow enough layer duration for the final particles to expire.

2. In **Producer**, **Position X/Y/Z** moves the emitter. **Radius X/Y/Z** controls its spread per axis. Use values near **0** for a point source or increase one radius for a line.

![Birth Rate · Frame 0 · Frames 1–3 · Frame 4 onward](./assets/diagram.svg)

3. Key **Birth Rate** from **0** to a positive value and back to **0** to limit emission. **Longevity (sec)** controls how long each particle survives. Stopping emission leaves existing particles alive.

4. In **Physics**, choose **Animation** for the motion model. With **Explosive**, **Velocity** sets initial outward speed, **Gravity** changes vertical acceleration and **Resistance** slows movement.

5. In **Particle**, choose **Particle Type**. **Birth Color** and **Death Color** define the endpoint colors for a birth-to-death color map. For additive blending, reduce **Birth Rate** if overlaps clip highlights.
