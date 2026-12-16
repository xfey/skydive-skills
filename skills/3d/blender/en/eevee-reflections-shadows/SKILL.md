---
name: blender-eevee-reflections-shadows
title: "EEVEE screen tracing, reflection probes and shadow sampling"
description: "Separate screen-trace misses from shadow noise and tune probes, thickness and shadow rays for a moving camera."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["EEVEE Next", "raytracing", "screen trace", "shadows", "light probe"]
sources:
  - title: "Blender 4.5 · Raytracing"
    url: "https://docs.blender.org/manual/en/4.5/render/eevee/render_settings/raytracing.html"
  - title: "Blender 4.5 · Sampling"
    url: "https://docs.blender.org/manual/en/4.5/render/eevee/render_settings/sampling.html"
  - title: "Blender 4.5 · Light Settings (EEVEE)"
    url: "https://docs.blender.org/manual/en/4.5/render/eevee/light_settings.html"
  - title: "Blender 4.5 · Light Probe Sphere"
    url: "https://docs.blender.org/manual/en/4.5/render/eevee/light_probes/sphere.html"
  - title: "Blender 5.0 · Raytracing"
    url: "https://docs.blender.org/manual/en/5.0/render/eevee/render_settings/raytracing.html"
---

# EEVEE screen tracing, reflection probes and shadow sampling

Screen traces use visible depth. Missing off-screen data and noisy shadow edges require separate controls.

- Choose **EEVEE** in Render Properties. Enable **Raytracing**, select **Method → Screen-Trace** and start at **1:2** resolution. Compare **1:1** for small details.

- For missing on-screen contacts increase **Screen Tracing → Precision**. Raise **Thickness** gradually if rays miss thin surfaces. Reduce it when reflections stretch or flicker.

- For off-screen loss use **Shift+A → Light Probe → Sphere** near the reflection area and cover it with the probe’s influence. A probe supplies an approximation when the ray leaves the screen.

![Reflection data · Screen hit · Off-screen → probe](./assets/setup-trace.svg)

- In `Render → Sampling → Shadows` compare **Rays 1 → 4** for noisy penumbrae. Raise **Steps** from **6 to 10** if soft shadow edges look stepped.

- For light leaks from the Area light enable **Shadow → Jitter** on that light. Enable **Jittered Shadows** for viewport preview and compare final frames with **F12**.

- If Blender reports **Shadow buffer full**, increase **Performance → Memory → Shadow Pool** or raise the least important light’s **Resolution Limit** to reduce demand.

![Penumbra sampling · 1 ray · noisy · 4 rays · cleaner](./assets/result-shadow.svg)
