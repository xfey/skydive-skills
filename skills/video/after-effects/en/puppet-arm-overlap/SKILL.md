---
name: after-effects-puppet-arm-overlap
title: "Puppet mesh, deformation and overlap pins"
description: "Control mesh density, constrain deformation and set which overlapping regions appear in front."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Puppet Position Pin", "Puppet Overlap Pin", "mesh", "character animation"]
sources:
  - title: "Animating with Puppet tools in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/animate-with-puppet-tools/animating-puppet-tools.html"
---

# Puppet mesh, deformation and overlap pins

Puppet builds a triangular mesh from the layer outline. Position pins constrain points, Bend pins adjust local rotation and scale, and Overlap pins set depth within a mesh.

1. For vector layers precompose with **Shift+Cmd+C** (Windows **Shift+Ctrl+C**) and move all attributes inside. Keep **Collapse Transformations** off. Allow transparent margins for deformation.

2. At the reference frame choose **Puppet Position Pin Tool**. Click inside the same connected region to place stationary and moving pins. Enable **Show Mesh** to inspect the triangles.

![Puppet mesh · Position pins · Deformation · Overlap priority](./assets/diagram.svg)

3. Adjust **Expansion** to include the edge without bridging unwanted gaps. With the **Advanced** engine increase **Density** for finer bends. Set mesh topology before animating.

4. Move the playhead and drag a position pin to key the deformation. Press **U** to retime its keys. Choose **Puppet Advanced Pin Tool** for direct control of position, scale and rotation at one point.

5. Use **Puppet Overlap Pin Tool** on the undeformed outline. Positive **In Front** brings an area forward relative to unpinned areas, negative values move it back. **Extent** sets the affected radius.
