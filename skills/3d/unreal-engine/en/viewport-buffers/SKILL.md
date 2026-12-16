---
name: unreal-engine-viewport-buffers
title: "Isolate geometry, lighting and GBuffer channels"
description: "Locate a shading problem by comparing the same view with different inputs removed."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["View Mode", "Lighting Only", "Buffer Visualization"]
sources:
  - title: "Epic Games · Viewport Modes in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/viewport-modes-in-unreal-engine?application_version=5.6"
---

# Isolate geometry, lighting and GBuffer channels

**Viewport → Lit (View Mode) → Buffer Visualization**

Locate a shading problem by comparing the same view with different inputs removed.

- **⌥4 (Alt+4)** returns to Lit. **⌥3 (Alt+3)** switches to Unlit to examine surface color without scene lighting.

- **⌥2 (Alt+2)** shows Wireframe. For Nanite's rendered triangles use Nanite Visualization → Triangles.

- **⌥6 (Alt+6)** selects Lighting Only with a neutral material. **⌥5 (Alt+5)** selects Detail Lighting and retains normal-map detail.

![Wireframe / Edges · Lighting Only / Neutral · GBuffer / Channels](./assets/controls.svg)

- Open **Buffer Visualization → Overview** in deferred rendering. Compare Base Color with Roughness and Metallic to catch misplaced packed channels.

- Choose **World Normal** to see orientation discontinuities. The console command `viewmode lit` restores normal shading.
