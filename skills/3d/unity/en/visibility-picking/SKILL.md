---
name: unity-visibility-picking
title: "Scene Visibility, isolation and picking locks"
description: "Hide branches, protect visible geometry from clicks and select through overlapping meshes."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Hierarchy", "Scene Visibility", "Scene Picking", "Isolation"]
sources:
  - title: "Unity 6 · Scene visibility"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/SceneVisibility.html"
  - title: "Unity 6 · Scene picking controls"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/ScenePickingControls.html"
---

# Scene Visibility, isolation and picking locks

**Hierarchy → Scene Visibility / Scene Picking**

Hide branches, protect visible geometry from clicks and select through overlapping meshes.

- Hover the left gutter. Click the eye to hide a branch in Scene while retaining its active state in Game view.

- Click the picking icon or press **L** over Scene to block viewport selection for the object and its descendants. Hierarchy selection still works.

- **Option** (Alt) + click either icon to change only the parent. Drag down the icon column to toggle consecutive rows.

![Eye Hide branch · L Block picking · Shift + H Isolate](./assets/controls.svg)

- Use **Shift+H** to isolate the selection and children. Repeat or click **Exit** to restore prior visibility, discarding temporary visibility edits.

- In **View Options**, turn off Scene Visibility to temporarily reveal hidden objects without clearing the stored eye states.

- **⌘** (Ctrl) + right-click over overlapping objects to choose from the picking list. Add **Shift** to extend the selection.
