---
name: affinity-designer-pdfx-print
title: "PDF/X-4 color, bleed, marks and fonts"
description: "Prepare a press PDF with specified process inks, spot plates and trim allowance."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Bleed", "Crop marks", "Spot plates", "PDF/X-4", "Embed fonts"]
sources:
  - title: "Affinity Designer 2 · Export"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ShareSavePrint/export.html"
  - title: "Affinity Designer 2 · Export Settings"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ExportPersona/exportSettings.html"
  - title: "Affinity Designer 2 · Setting bleed"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ShareSavePrint/bleed.html"
  - title: "Affinity Designer 2 · Spot colors"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Clr/spotClr.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# PDF/X-4 color, bleed, marks and fonts

Prepare a press PDF with specified process inks, spot plates and trim allowance.

1. Set **File > Document Setup > Bleed** to the specified allowance and extend edge artwork through it. Use **File > Export** with **⌥⇧⌘S** (**Ctrl+Alt+Shift+S**), choose **PDF** and the output **Area** and set **Advanced > Compatibility > PDF/X-4**.

2. For a CMYK job choose **Color Space > CMYK** and the supplied **Profile**. **Convert image color spaces** also converts placed images. Enable **Honor spot colors** to retain separate inks and set **Overprint black** to the press specification.

![PDF/X-4 color, bleed, marks and fonts · Bleed · Crop marks · Spot plates](./assets/controls.svg)

3. Enable **Include bleed**. If marks are requested, turn on **Include printers marks**, keep **Crop marks** and clear unwanted marks. Marks indicate trim positions and add no image content to the bleed.

4. Under **Embed fonts**, use **All Fonts** for embeddable type or **Text as Curves** for required outlines. Outlining affects the PDF copy and sacrifices text search and editing while preserving the source document.
