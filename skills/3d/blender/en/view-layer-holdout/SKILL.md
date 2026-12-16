---
name: blender-view-layer-holdout
title: "View Layer exclusion, holdouts and indirect visibility"
description: "Separate collection visibility per layer and choose between removal, alpha cutouts and indirect contributions."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["View Layer", "Holdout", "Indirect Only", "Collections"]
sources:
  - title: "Blender 4.5 · Introduction"
    url: "https://docs.blender.org/manual/en/4.5/scene_layout/view_layers/introduction.html"
  - title: "Blender 4.5 · Interface"
    url: "https://docs.blender.org/manual/en/4.5/editors/outliner/interface.html"
  - title: "Blender 4.5 · Film"
    url: "https://docs.blender.org/manual/en/4.5/render/cycles/render_settings/film.html"
  - title: "Blender 4.5 · Render Layers Node"
    url: "https://docs.blender.org/manual/en/4.5/compositing/types/input/scene/render_layers.html"
---

# View Layer exclusion, holdouts and indirect visibility

Collections organize objects. Each View Layer can apply its own visibility rules to the same collection hierarchy.

- Group selected objects with **M → New Collection**. In the top bar use the button beside **View Layer** to create another layer with **Copy Settings**.

- In the Outliner’s **View Layer** mode open the filter popover to show restriction columns. Uncheck a collection to exclude that branch from the active layer. Objects linked to another included collection may remain.

- For an occluding silhouette enable **Holdout** on an included collection and **Render Properties → Film → Transparent**. The silhouette cuts alpha where it covers objects behind it.

![Effect on a surface behind the collection](./assets/controls.svg)

- In Cycles use **Indirect Only** to keep shadows and reflections without direct camera visibility. The Outliner eye controls viewport display and does not select a render pass.

- Render with **F12**. In the Compositor use **Shift+A → Render Layers** once per layer and choose the corresponding layer in each node. Feed the foreground and background to **Alpha Over**.
