---
name: affinity-photo-perspective-mesh-warp
title: "Live Perspective and Mesh Warp control points"
description: "Rectify a plane, project a layer into a quadrilateral or deform only selected mesh patches."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Distort", "Live Filters", "Perspective", "Destination", "Mesh Warp"]
sources:
  - title: "Affinity Photo 2 · Perspective filter"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_perspective.html"
  - title: "Affinity Photo 2 · Mesh Warp"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_meshWarp.html"
  - title: "Affinity Photo 2 · Mesh warping"
    url: "https://affinity.help/photo2/en-US.lproj/pages/SizeTransform/meshWarping.html"
---

# Live Perspective and Mesh Warp control points

Rectify a plane, project a layer into a quadrilateral or deform only selected mesh patches.

1. Open **Layer > New Live Filter Layer > Distort > Perspective**. In **Source**, position the four corners on converging lines while the image stays still. The mapped region straightens to the canvas.

2. In **Destination**, the image follows the corner handles. Enable **Show grid** for alignment. The live filter uses one plane. **Filters > Distort > Perspective** also offers two planes and **Autoclip**.

![Live Perspective and Mesh Warp control points · Perspective · Destination · Mesh Warp](./assets/controls.svg)

3. For a local warp choose **Mesh Warp** under the live distortion filters. Double-click the top edge to add a vertical line or a side edge for a horizontal line. Double-click inside to add an intersection.

4. In **Destination** drag a node, tangent or patch center. **Shift-click** selects multiple nodes. **Smooth** links tangents for continuous bends. Click **Done** and double-click the filter later to revise.
