---
name: rhino-subd-bridge-stitch
title: "Bridge strips and Stitch locations"
description: "Connect equal-count boundaries with new faces or move paired components together."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Bridge", "Stitch", "SubD", "Edge Loop", "Alignment"]
sources:
  - title: "McNeel · Rhino 8 · Bridge"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/bridge.htm"
  - title: "McNeel · Rhino 8 · Stitch"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/stitch.htm"
---

# Bridge strips and Stitch locations

For both meshes and SubDs, count the edges in the two chains. Matching counts establish one-to-one correspondence.

- Run **Bridge** (`_Bridge`). Select the first naked chain or face group, press Enter, then repeat for the second. Double-click an edge to follow a loop.

- Click bridge endpoints to align chain direction. For closed loops move the seam marker until the connecting edges run without twisting.

![Bridge strips and Stitch locations · Bridge / Stitch · Average / Stitch · First](./assets/controls.svg)

- Increase **Segments** for a smoother bridge. **Straightness** controls curvature. Enable **Join** to attach the strip and **Crease** for sharp attachments.

- **Edit Tools → Stitch** (`_Stitch`) matches vertex pairs or equal-count edge sets without an intervening strip. Enter uses **Average**. **First** or **Second** holds that set in place.
