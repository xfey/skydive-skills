---
name: photoshop-knockout-type
title: "Knockout depth, Fill Opacity and layer group boundaries"
description: "Compare Shallow and Deep knockout and preserve layer effects independently of the source fill."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Knockout, Fill Opacity, Layer Style, type]
sources:
  - title: "Create texture effects with Knockout in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/apply-layer-effects/create-texture-effects-with-knockout.html"
  - title: "Layer style effects and options in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/apply-layer-effects/layer-style-effects-and-options-overview.html"
---

# Knockout depth, Fill Opacity and layer group boundaries

Knockout uses the opaque part of a layer as a hole through the layers beneath it. Text and shape layers remain editable.

1. Place a type or shape layer above the layers to cut through. Select these layers and press **Cmd+G** (Windows **Ctrl+G**). Leave the intended reveal layer below the group.
2. Select the top layer and open `Layer > Layer Style > Blending Options`. Under **Advanced Blending**, **Knockout > Shallow** stops at the bottom of the group.

![Knockout depth · None, Shallow, Deep · no Background](./assets/diagram.svg)

3. **Deep** passes through groups to the **Background** layer, or to transparency if none exists. **None** restores ordinary blending.
4. Set **Fill Opacity 0%** to hide the source fill. Leave **Opacity 100%** to retain effects such as **Stroke**. Lowering overall Opacity also fades the effects.

![Layers · Knockout layer, Group content, Below group](./assets/settings.svg)
