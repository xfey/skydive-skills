---
name: powerpoint-smartart-shapes
title: "SmartArt hierarchy and conversion to shapes"
description: "Control a diagram through outline levels before separating its generated shapes."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [SmartArt Design, Text Pane, Promote, Demote, Convert to Shapes]
sources:
  - title: "Create a SmartArt graphic from scratch | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/graphics-visuals/create-a-smartart-graphic-from-scratch"
  - title: "Create an organization chart in Office by using SmartArt | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/graphics-visuals/create-an-organization-chart-in-office-by-using-smartart"
  - title: "Adding Shapes to Existing SmartArt Graphics in PowerPoint 2016 for Windows | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/chartsdiagrams/2016/add-new-shapes-smartart.html"
---

# SmartArt hierarchy and conversion to shapes

Choose `Insert > SmartArt` and a hierarchy layout. Open `SmartArt Design > Text Pane`. Each top-level entry maps to a node or peer supported by the layout.

1. Return (Windows Enter) creates a sibling. Tab demotes an entry beneath the preceding item. Shift+Tab promotes it. **Add Shape Before/After** inserts a peer and **Add Shape Below** adds a child where supported.

2. Change **Layouts** while the outline is still live. A red X in the pane signals content the current layout cannot display. Switch to a layout with enough slots.

![Text Pane (Tab) · Hierarchy (Auto layout) · Convert to Shapes (Independent)](./assets/smartart-shapes.svg)

3. Duplicate the graphic with ⌘D (Windows Ctrl+D). Choose `SmartArt Design > Convert > Convert to Shapes` or the corresponding context command. Mac may show **Convert to Shapes** directly.

4. Ungroup with ⌘⌥⇧G (Windows Ctrl+Shift+G) to reposition connectors and nodes separately. Conversion removes automatic reflow and the SmartArt text pane.
