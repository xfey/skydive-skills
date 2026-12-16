---
name: photoshop-layer-comps-variants
title: "Layer Comps capture, update and file export"
description: "Capture layer visibility, position and appearance in a PSD and export each comp as a separate file."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Layer Comps, design variants, visibility, export]
sources:
  - title: "Create and manage layer comps in Adobe Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/create-layer-compositions/create-and-manage-layer-comps.html"
  - title: "Duplicate Smart Objects in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/smart-objects/duplicate-an-embedded-smart-object.html"
---

# Layer Comps capture, update and file export

A layer comp stores the selected properties of existing layers. Text content and pixel edits are shared across comps. Use separate layers and record visibility for different content.

1. Open `Window > Layer Comps`. Arrange the current layer state, click **Create New Layer Comp** and enter a name.
2. Capture **Visibility**, **Position** and **Appearance (Layer Style)**. For nested PSDs with their own comps also include **Layer Comp Selection for Smart Objects**.
3. Change one or more recorded properties and create another comp. Click the box beside a comp name to apply it. Unrecorded properties stay at their current values.

![Saved states · Light, Dark, Shared logo](./assets/diagram.svg)

4. To revise a stored state, apply it first, edit the layers, then click **Update Layer Comp**. A warning icon can indicate that a referenced layer was deleted.
5. Choose `File > Export > Layer Comps to Files`. Select PNG and a destination, then **Run**. Each filename includes the comp name.

![What a comp records · Visibility, Position, Pixel edits](./assets/settings.svg)
