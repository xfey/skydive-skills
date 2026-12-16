---
name: unreal-engine-vertex-pivot
title: "Temporary pivots and vertex-to-vertex placement"
description: "Choose the source corner for translation and decide whether its pivot follows later selections."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Pivot Offset", "Vertex Snapping", "MMB"]
sources:
  - title: "Epic Games · Actor Snapping in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/actor-snapping-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Viewport Controls in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/viewport-controls-in-unreal-engine?application_version=5.6"
---

# Temporary pivots and vertex-to-vertex placement

**Viewport → select actor → W → right-click → Pivot**

Choose the source corner for translation and decide whether its pivot follows later selections.

- Use **⌥ (Alt) + middle-click** on the desired point or drag the gizmo centre with MMB. The widget moves independently of the geometry.

- Hold **V** during a middle-button pivot drag to target a source vertex. Zoom in to separate closely spaced corners.

- With Move active hold **V** and drag the actor by the widget with LMB toward the destination vertex. Release the mouse before V.

![MMB / Move pivot · V + drag / Match corners · Set offset / Per actor](./assets/controls.svg)

- Reselecting normally clears a temporary pivot. Choose **Pivot → Set as Pivot Offset** before deselecting to retain an actor-specific offset.

- **Reset Pivot Offset** restores the asset origin. Modeling Mode's **Edit Pivot** instead changes the mesh asset shared by instances.
