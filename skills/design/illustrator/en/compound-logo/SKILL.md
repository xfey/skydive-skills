---
name: illustrator-compound-logo
title: "Build a cloud logo with a movable cutout"
description: "Merge overlapping lobes with Shape Builder and keep the negative space editable in Pathfinder."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Shape Builder, Pathfinder, compound shape, logo]
sources:
  - title: "Create shapes using the Shape Builder tool"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/create-shapes-using-the-shape-builder-tool.html"
  - title: "Create compound shapes with Pathfinder"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/create-compound-shapes-with-pathfinder.html"
  - title: "Pathfinder panel overview"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/pathfinder-panel-overview.html"
  - title: "Design a Modern Gradient Logo Using Adobe Illustrator’s Shape Builder Tool"
    url: "https://blog.spoongraphics.co.uk/tutorials/videos/design-a-modern-gradient-logo-using-adobe-illustrators-shape-builder-tool"
---

# Build a cloud logo with a movable cutout

Build the silhouette first. The separate circle that punches the hole stays adjustable even after the cloud is one path.

1. Overlap three circles on a rounded base. Select all four and press **Shift+M** for **Shape Builder**. Start dragging inside the region whose fill you want to keep.
2. Cross each internal seam, including narrow lenses. Hold **Option** (Windows **Alt**) and click any protruding scrap to erase it.

![Merge the outer silhouette · Three circles plus a base · Drag through every intersection](./assets/setup.svg)

3. Place a small circle inside the cloud, above it in the stacking order. Select both and open `Window > Pathfinder`.
4. Under **Shape Modes**, **Option**-click (Windows **Alt**-click) **Minus Front** to make a compound shape. A plain click commits the subtraction.
5. Expand the group entry in `Window > Layers` and select the circle alone to reposition it. Use **Expand** in Pathfinder only for a final flattened copy.

![Subtract a live circle · Front circle cuts the cloud · Move the circle inside the shape](./assets/result.svg)
