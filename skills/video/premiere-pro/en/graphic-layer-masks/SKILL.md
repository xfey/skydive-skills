---
name: premiere-pro-graphic-layer-masks
title: "Graphic Layer Masks: Text, Shape, Fill and Invert"
description: "Use an editable text or shape layer as a mask for layers beneath it in the same graphic."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Mask with Text", "Mask with Shape", "Properties", "clip layer"]
sources:
  - title: "Mask with text or shape in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/mask-with-text-or-shape-using-properties-panel.html"
  - title: "Create clip layers in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/create-a-clip-layer.html"
  - title: "Group text and graphic layers in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/group-text-and-graphic-layers.html"
---

# Graphic Layer Masks: Text, Shape, Fill and Invert

The mask operates inside the graphic’s layer stack. Grouping limits which lower layers it affects.

1. Create text with **T** or draw a shape. Select the graphic and open **Window > Properties > New Layer > From File** to add an image or video as a clip layer.

2. Place the text or shape above the content. **Shift-click** the relevant layers and choose **Create Group** to keep other layers outside the mask.

3. Select the upper layer and enable **Appearance > Mask with Text** or **Mask with Shape**. Its silhouette reveals lower content inside the group.

![Shape coverage within a graphic](./assets/controls.svg)

4. Enable **Mask Only Fill** to exclude stroke and shadow from the mask. **Invert** reveals the exterior and cuts away the interior.

5. Move the mask layer to reposition the aperture. Move the clip layer to change the visible crop. **Vector Motion** in **Effect Controls** (**Shift+5**) transforms the entire graphic.
