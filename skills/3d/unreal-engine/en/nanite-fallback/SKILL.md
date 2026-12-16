---
name: unreal-engine-nanite-fallback
title: "Nanite build settings and fallback geometry"
description: "Budget fallback triangles independently of Nanite's streamed detail."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Nanite", "Fallback Triangle Percent", "Preserve Area"]
sources:
  - title: "Epic Games · Nanite Virtualized Geometry in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · MacOS Development Requirements for Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/macos-development-requirements-for-unreal-engine?application_version=5.6"
---

# Nanite build settings and fallback geometry

**Content Browser → right-click static meshes → Nanite → Enable**

Budget fallback triangles independently of Nanite's streamed detail.

- For one mesh open **Details → Nanite Settings → Enable Nanite Support** in the Static Mesh Editor. Apply Changes to rebuild, then save. On macOS, Epic lists Nanite and VSM as beta on M2 or newer Apple Silicon.

- **Keep Triangle Percent** and **Trim Relative Error** trim stored Nanite data. Start at full triangles and zero trim error to retain source detail.

- Set **Fallback Target → Percent Triangles** to edit **Fallback Triangle Percent**. A value of 25% targets roughly a quarter of source triangles in the fallback.

![Nanite / Stream detail · Fallback / Reduce · Preserve Area / Expand](./assets/controls.svg)

- **Fallback Relative Error** offers error-based reduction. Inspect **Show → Nanite Fallback** for silhouette loss affecting complex collision or default ray tracing proxies.

- Enable **Preserve Area** for disconnected foliage whose leaves thin out at distance. It expands open boundaries and can distort rigid hard-surface edges.
