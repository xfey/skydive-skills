---
name: rhino-render-materials
title: "Physically based materials, environments and rendering"
description: "Assign materials by layer or object and control reflected lighting with environment settings."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Materials", "Environments", "Render", "BatchRenderNamedViews", "PBR", "Roughness", "Environment"]
sources:
  - title: "McNeel · Rhino 8 · Materials"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/materials.htm"
  - title: "McNeel · Rhino 8 · Environments"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/environments.htm"
  - title: "McNeel · Rhino 8 · Render"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/render.htm"
  - title: "McNeel · Rhino 8 · NamedView"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/namedview.htm"
---

# Physically based materials, environments and rendering

Open **Materials** (`_Materials`) and choose **Add material → Physically Based**. Switch the viewport to Rendered to see assignments.

- Right-click a swatch for **Assign to Layers** or drag it to a specific object. Objects using the layer material follow subsequent layer changes. A direct object assignment overrides that source.

- **Base Color** supplies color, **Metallic** changes the reflection model and **Roughness** broadens reflections. At 0% roughness reflections are sharp. Use texture slots for spatial variation.

![Physically based materials, environments and rendering · Low roughness / High roughness / Environment](./assets/controls.svg)

- In **Environments** (`_Environments`) create a **Basic Environment**, load a background image and match its projection. Use **Equirectangular** for a latitude-longitude panorama. Adjust rotation for highlight direction and intensity for brightness.

- Set the environment for background, skylight or reflections in rendering settings. Use **Render → Render** (`_Render`) for the current view or `_BatchRenderNamedViews` for saved cameras.
