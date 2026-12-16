---
name: affinity-designer-effect-instances
title: "Layer effect instances and fill opacity"
description: "Stack outlines, shadows or overlays and hide source content independently of effects."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Outline", "Duplicate effect", "Fill Opacity", "Layer Effects"]
sources:
  - title: "Affinity Designer 2 · Using layer effects"
    url: "https://affinity.help/designer2/en-US.lproj/pages/LayerFX/create_layerFX.html"
  - title: "Affinity Designer 2 · Quick FX panel"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Panels/layerFxPanel.html"
  - title: "Affinity Designer 2 · Transform panel"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Panels/transformPanel.html"
---

# Layer effect instances and fill opacity

Stack outlines, shadows or overlays and hide source content independently of effects.

1. Select a vector object or a clipped child and choose **Layer > Layer Effects**. Enable an effect and click its name for full settings. **Quick FX** exposes a smaller set of controls.

2. Use **Duplicate effect** on an outline, shadow or overlay. Give each instance distinct settings, then reorder instances. For concentric edges put the wider outline behind the narrow one.

![Layer effect instances and fill opacity · Outline · Duplicate effect · Fill Opacity](./assets/controls.svg)

3. Lower **Quick FX > Fill Opacity** to hide the underlying object while keeping its effects visible. Changing opacity on the layer itself fades the combined result.

4. Click the layer’s **fx** icon to reopen the dialog. **Delete effect** removes one instance. When resizing, use **Transform > Scale Override** to control whether effect radii follow the object.
