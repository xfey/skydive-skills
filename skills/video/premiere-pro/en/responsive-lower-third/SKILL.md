---
name: premiere-pro-responsive-lower-third
title: "Pin a lower third to text and protect its animation"
description: "Pin a rectangle to a name, preserve two ten-frame moves and export a reusable Premiere MOGRT."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["responsive design", "Pin To", "lower third", "MOGRT", "Essential Graphics"]
sources:
  - title: "Create responsive graphics in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/create-responsive-graphics.html"
  - title: "Preserve intro and outro animations in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/preserve-intro-outro-animations-while-creating-responsive-design-graphics.html"
  - title: "Animate layers using Properties panel in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/animate-layers-using-properties-panel.html"
  - title: "Export graphics as Motion Graphics templates in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/export-graphic-as-a-motion-graphics-template.html"
---

# Pin a lower third to text and protect its animation

Build one graphic that accepts both a short name and a long one. In Premiere 25 and later, graphic editing moved from Essential Graphics to **Properties**.

1. Use **T** to type a name. In the same graphic draw a rectangle and drag its layer below the text in **Properties**. Leave 24 px horizontal and 12 px vertical padding.
2. Select the rectangle. Under **Responsive Design – Position > Pin To**, choose the name layer and activate all four edges in the diagram. Replace the name to test the margins.

![Four pinned edges keep the padding](./assets/before-after.png)

3. Select the graphic without an individual layer. In **Effect Controls** (**Shift+5**) animate **Vector Motion > Position** from 80 px left of rest to rest over the first 10 frames. Reverse the move over the final 10.
4. In **Properties** set **Intro duration** and **Outro duration** to **00:00:00:10** each. Drag the graphic edge from 3 to 6 seconds. Only the middle hold should stretch.
5. Select just this Premiere graphic, right-click **Export As Motion Graphics Template** and save the .mogrt. This command is unavailable for imported After Effects templates.

![Only the middle stretches](./assets/protected.svg)
