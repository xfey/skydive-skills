---
name: photoshop-puppet-warp-pins
title: "Puppet Warp mesh density, pin rotation and depth"
description: "Change mesh flexibility, constrain fixed regions and control rotation and overlap with pins."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Puppet Warp, pins, mesh, pose]
sources:
  - title: "Distort image areas with Puppet Warp in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/artistic-stylize-filters/distort-specific-image-areas-with-puppet-warp.html"
  - title: "Bend anything in Photoshop with Puppet Warp. Free tutorial - PhotoshopCAFE"
    url: "https://photoshopcafe.com/bend-anything-photoshop-puppet-warp-free-tutorial/"
---

# Puppet Warp mesh density, pin rotation and depth

A pin constrains the mesh at its position. Place stationary pins first, then add pins where the surface needs to bend or move.

1. For a masked layer choose `Layer > Smart Objects > Convert to Smart Object` to include the mask inside the source. Choose `Edit > Puppet Warp` or use **Cmd+F** (Windows **Ctrl+F**) and search `Puppet Warp`.
2. **Mode** controls elasticity. **Rigid** resists bending, **Normal** allows moderate flex and **Distort** permits greater stretching. Higher **Density** adds mesh points for finer control.
3. **Expansion** moves the mesh boundary in pixels. Reduce it if separate edges become connected. Click to add pins and drag to deform. **Shift-click** to select multiple pins.

![Pin placement · Fixed pins, Rotation pivot, Moved pin](./assets/diagram.svg)

4. **Rotate > Auto** follows deformation. To set a fixed rotation, hold **Option** (Windows **Alt**) near a pin and drag the rotation ring. Use the **Pin Depth** buttons to move overlapping regions forward or backward.
5. Toggle **Show Mesh** to inspect the outline. Select a pin and press **Delete** to remove it. Press **Return** (Windows **Enter**) to commit.

![Pin controls · Stationary pin, Rotation ring, Pin Depth](./assets/settings.svg)
