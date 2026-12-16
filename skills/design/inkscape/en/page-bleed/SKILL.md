---
name: inkscape-page-bleed
title: "Page margins and bleed"
description: "Set interior alignment limits and extra artwork beyond the trim edge independently."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Pages Tool", "Page Margins", "Page Bleed", "Trim"]
sources:
  - title: "Inkscape · Guide · Managing the Workspace"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/managing-workspace.html"
  - title: "Inkscape · 1.4.2 source · toolbar-page.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/toolbar-page.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Page margins and bleed

Set interior alignment limits and extra artwork beyond the trim edge independently.

1. Select a page with the **Pages Tool**. Click the icon in **Page Margins** on the toolbar to expose individual sides and **Page Bleed**. The page rectangle represents the finished size.

2. Type a common inset or open the side fields to enter top, right, bottom and left margins separately. Enable margin snapping in the snap controls to position objects on these guides.

![Page margins and bleed · Inner margin · Trim edge · Bleed area](./assets/controls.svg)

3. Set outward bleed and extend edge artwork into that band. The setting alone cannot create missing image content.

4. For equal bleed b, the outer size is **(W + 2b) × (H + 2b)**. Compare the export area with that size before adding any extra export margin.
