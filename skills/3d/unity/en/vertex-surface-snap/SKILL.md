---
name: unity-vertex-surface-snap
title: "Vertex and collider surface snapping"
description: "Choose a temporary mesh vertex as the grab point or project the handle onto a collider."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Move", "Vertex Snapping", "Surface Snapping"]
sources:
  - title: "Unity 6 · Position GameObjects"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/PositioningGameObjects.html"
  - title: "Unity 6 · Scene picking controls"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/ScenePickingControls.html"
---

# Vertex and collider surface snapping

**Scene → Tools → Move (W)**

Choose a temporary mesh vertex as the grab point or project the handle onto a collider.

- Select the source mesh. Orbit until the source corner and destination are both visible.

- Hold **V** before pressing the mouse. Move across the source to see the handle jump between actual vertices.

- Left-drag from the chosen vertex to a target vertex. Release the mouse before **V**. **Shift+V** toggles persistent vertex snapping.

![V Source vertex · V + drag Match corners · Shift + ⌘ (Ctrl) Collider hit](./assets/controls.svg)

- For a surface, hold **Shift+⌘** (Shift+Ctrl) while dragging the Move handle over a target with a 3D Collider.

- Add that chord during a **V** drag to land the grabbed vertex on a face. A coarse Box Collider can sit above a detailed visible mesh.

- Snapping moves the object without rewriting its pivot. For a tilted face, check orientation separately with **E**.
