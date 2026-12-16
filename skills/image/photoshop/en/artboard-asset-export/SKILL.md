---
name: photoshop-artboard-asset-export
title: "Artboards, linked Smart Objects and multi-scale Export As"
description: "Share external artwork across artboards and define output dimensions, suffixes and color profiles per export."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [artboards, Export As, linked Smart Objects, PNG, 2x]
sources:
  - title: "Get started with artboards | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/layout-design-tools/get-started-artboards.html"
  - title: "Fine-tune export settings in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/save-and-export/export-files-to-different-formats/fine-tune-your-export-settings-using-the-export-as-option.html"
  - title: "Export files in multiple sizes in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/save-and-export/export-files-to-different-formats/export-files-in-different-sizes.html"
  - title: "Create linked Smart Objects in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/smart-objects/create-linked-smart-objects.html"
  - title: "Package and relink Smart Objects in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/smart-objects/package-linked-smart-objects.html"
---

# Artboards, linked Smart Objects and multi-scale Export As

Export size equals artboard pixel dimensions multiplied by the scale. A **2x** export doubles each dimension and quadruples the pixel count. Raster sources need sufficient detail at the largest output size.

1. Create an **Artboard** document. With the **Artboard Tool** nested under **Move (V)** add a second board with **+**. Set each size in **Properties** and name the boards.
2. Select an artboard in **Layers** and choose `File > Place Linked`. Duplicate the instance with **Cmd+J** (Windows **Ctrl+J**) and move the copy to another artboard group. Both share a source but retain independent transforms.
3. Select the artboard rows, right-click and choose **Export As**. Select the previews to edit them together. Choose **PNG** and **Transparency** to preserve transparent areas.

![Responsive artwork · Linked source, Mobile, Wide](./assets/diagram.svg)

4. In **Scale All** keep **1x** with no suffix and add **2x** with `@2x`. Enable **Convert to sRGB**. Export and group results by board name.
5. For handoff, save the PSD and use `File > Package` to collect the linked sources.

![Export As · Mobile 1x, Mobile 2x, Wide 2x](./assets/settings.svg)
