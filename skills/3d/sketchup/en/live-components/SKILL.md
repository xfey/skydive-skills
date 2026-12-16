---
name: sketchup-live-components
title: "Live Components and configuration scope"
description: "Preview configurable Warehouse geometry and separate variants before changing a definition."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Live Components", "3D Warehouse", "Configure", "Make Unique"]
sources:
  - title: "SketchUp · SketchUp Live Components"
    url: "https://help.sketchup.com/en/sketchup-live-components"
  - title: "SketchUp · Changing a Single Component Instance"
    url: "https://help.sketchup.com/en/sketchup/changing-single-component-instance"
  - title: "SketchUp · Interacting with Dynamic Components"
    url: "https://help.sketchup.com/en/sketchup/interacting-dynamic-components"
  - title: "SketchUp · Accessing 3D Warehouse"
    url: "https://help.sketchup.com/en/3d-warehouse/accessing-3d-warehouse"
---

# Live Components and configuration scope

Open **Getting Started → 3D Warehouse** and filter for **Live Components**. On a model page choose **Configure** to open the interactive preview.

- Change the available dimensions, choices or sliders. Orbit the preview to see which pieces regenerate, then download and place the configured component.

- In SketchUp right-click → **Configure Live Component**, or double-click the instance. The controls belong to the published component and vary with its author.

![Configure  ·  shared width · Make Unique  ·  one variant](./assets/controls.svg)

- Configuration affects the definition and all its instances. Right-click a copy → **Make Unique** before changing its parameters to keep the original configuration elsewhere.

- An external **Scale** operation transforms the placed instance. A configuration dimension regenerates its contents and may alter counts or spacing as well as size.

- For a **Dynamic Component**, use **Window → Component Options** and **Tools → Interact** instead. Those controls expose attributes and click actions supplied by the Dynamic Components extension.
