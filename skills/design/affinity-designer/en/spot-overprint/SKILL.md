---
name: affinity-designer-spot-overprint
title: "Spot inks, knockout and overprint"
description: "Distinguish a separate ink plate from the choice to print over underlying ink."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Spot", "Knockout", "Overprint", "Honor spot colors"]
sources:
  - title: "Affinity Designer 2 · Spot colors"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Clr/spotClr.html"
  - title: "Affinity Designer 2 · Overprinting"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Clr/overprint.html"
  - title: "Affinity Designer 2 · Export Settings"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ExportPersona/exportSettings.html"
---

# Spot inks, knockout and overprint

Distinguish a separate ink plate from the choice to print over underlying ink.

1. In **Window > Swatches** select a document palette. Choose **Add Global Color** from the panel menu, name the ink, enable **Spot** and click **Add**. A lower-right dot marks the spot swatch.

2. Apply that swatch to the target fill or stroke. Enable **Honor spot colors** on PDF export to retain the separate ink. Disabling it converts the spot into the export color space.

![Spot inks, knockout and overprint · Spot · Knockout · Overprint](./assets/controls.svg)

3. Right-click a global swatch > **Overprint**. Its curved upper-right tab marks overprinting. Knockout clears the underlying ink within the shape. Overprint leaves that ink in place and can darken the overlap.

4. Use a CMYK **PDF/X** workflow for overprint. **Overprint black** separately governs CMYK black at export. Inspect the resulting separations with overprint simulation before sending the plates.
