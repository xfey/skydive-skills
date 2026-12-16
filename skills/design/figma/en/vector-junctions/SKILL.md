---
name: figma-vector-junctions
title: "Vector networks, Bend handles and regional fills"
description: "Join multiple segments at shared vertices, adjust Bézier continuity and fill enclosed regions independently."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [vector networks, Pen, Bend, Paint]
sources:
  - title: "Vector networks"
    url: "https://help.figma.com/hc/en-us/articles/360040450213-Vector-networks"
  - title: "Edit vector layers"
    url: "https://help.figma.com/hc/en-us/articles/360039957634-Edit-vector-layers"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Vector networks, Bend handles and regional fills

A vector network permits more than two segments at one vertex. Moving a shared vertex updates every connected segment.

- Press **Enter** on a vector layer for vector edit mode. With **Pen** (**P**), click an existing point and connect to another point in the same network.

- Connect two nonadjacent vertices of a closed path to divide its interior. A visually coincident segment on another layer leaves the region undivided. To combine separate vector layers into one editable network, duplicate them first and run Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Flatten** on the copies.

- Select **Bend** in the secondary toolbar. Click a point or segment and adjust the handles. Handle direction sets the tangent and length controls how far the curve bends.

![Three segments share each endpoint and divide the network into two regions](./assets/vector-junctions.svg)

- Under **Mirroring**, choose **No mirroring** for independent handles, **Mirror angle** for a common tangent or **Mirror angle and length** for symmetric handles.

- Choose **Paint** and click a highlighted region to apply its fill. If adjacent areas highlight together, check for a gap or a separate vector layer. Press **Enter** to finish.
