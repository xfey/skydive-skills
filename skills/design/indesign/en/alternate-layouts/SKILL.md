---
name: indesign-alternate-layouts
title: "Alternate layouts and liquid page rules"
description: "Adapt objects to new page dimensions and choose which text and style relationships survive duplication."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Alternate Layout", "Liquid Layout", "Page Tool", "Link Stories"]
sources:
  - title: "Liquid page rules overview"
    url: "https://helpx.adobe.com/indesign/desktop/layout-and-grid-tools/apply-layout-adjustments/liquid-page-rules-overview.html"
  - title: "Create alternate layouts"
    url: "https://helpx.adobe.com/indesign/desktop/layout-and-grid-tools/apply-layout-adjustments/create-alternate-layouts.html"
  - title: "Alternate layout options"
    url: "https://helpx.adobe.com/indesign/desktop/layout-and-grid-tools/apply-layout-adjustments/alternate-layout-options.html"
---

# Alternate layouts and liquid page rules

One INDD can contain several layouts. Each source page carries one liquid rule for responding to a size change.

1. **Preview.** Select the Page tool (`⇧P`, Windows `Shift+P`), target a page and choose a **Liquid Page Rule** in Control. Drag a page handle to preview. Hold `⌥` (`Alt`) while dragging to commit the size.

2. **Scale** resizes the composition proportionally and can leave gaps. **Re-center** moves the composition to the new center at its existing size.

![Scale · All dimensions change together · Object-based · Pin edges · flexible frame width](./assets/alternate-layouts.svg)

3. **Guide-based** stretches objects crossed by liquid guides. **Object-based** uses edge pins and flexible width or height per object. Pin both sides of a flexible frame to maintain side gaps.

4. **Duplicate.** Choose `Layout > Create Alternate Layout`, source pages and size. **Preserve Existing** honors page rules. **Link Stories** exposes text updates in Links. Copy text styles to a new group for independent formatting.
