---
name: affinity-designer-origin-bounds
title: "Transform origin and selection box orientation"
description: "Set an external pivot and switch resize handles between object, page and grid axes."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Transform origin", "Base box", "Regular bounds", "Cycle Selection Box"]
sources:
  - title: "Affinity Designer 2 · Rotating and shearing objects"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ObjectControl/rotateShear.html"
  - title: "Affinity Designer 2 · Selecting objects"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ObjectControl/select.html"
  - title: "Affinity Designer 2 · Isometric and axonometric grids"
    url: "https://affinity.help/designer2/en-US.lproj/pages/DesignAids/grids_axonometric.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Transform origin and selection box orientation

Set an external pivot and switch resize handles between object, page and grid axes.

1. With **Move Tool (V)** select **Enable Transform Origin**. Drag the origin to an edge, another object’s node or an external pivot. Rotate with a corner handle and hold **Shift** for 15° increments.

2. The **Transform** panel uses this origin unless you override it with the anchor selector. Double-click the origin to recenter it. Rotating around an off-object pivot also changes object position.

![Transform origin and selection box orientation · Transform origin · Base box · Regular bounds](./assets/controls.svg)

3. Press **.** or choose **Select > Cycle Selection Box**. **Base box** follows the transform. **Regular bounds** aligns the box to the page. **Planar bounds** follows the active axonometric plane.

4. Use **Select > Set Selection Box**, **⌘.** (**Ctrl+.**), to keep that orientation on reselection. Cycling the box changes the axes available for resizing while leaving the artwork stationary.
