---
name: sketchup-follow-me
title: "Follow Me paths and revolutions"
description: "Sweep a face around a chain, revolve a profile and avoid missing facets at small radii."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Follow Me", "Sweep", "Revolution", "Tiny Faces"]
sources:
  - title: "SketchUp · Extruding with Follow Me"
    url: "https://help.sketchup.com/en/sketchup/extruding-follow-me"
  - title: "SketchUp · Scaling Your Model or Parts of Your Model"
    url: "https://help.sketchup.com/en/sketchup/scaling-your-model-or-parts-your-model"
  - title: "SketchUp · Dividing, Splitting, and Exploding Lines and Faces"
    url: "https://help.sketchup.com/en/sketchup/dividing-splitting-and-exploding-lines-and-faces"
---

# Follow Me paths and revolutions

**Tools → Follow Me** sweeps a face along connected edges. Draw the profile perpendicular to the first segment. Its offset from the path controls where the sweep runs.

- For the full run, select just the path with **Space** and **Shift**. Activate Follow Me and click the profile face. A gap stops the chain and a branch makes the route ambiguous.

- For a partial sweep, clear the selection, activate Follow Me and drag the face along successive edges. Keep the pointer over the intended path and release at the endpoint.

![Preselect the path · Revolve around the blue axis](./assets/controls.svg)

- For a lathe operation draw a circle normal to the rotation axis. Draw a closed half-section in a plane through that axis. Select the circle’s rim, activate Follow Me and click the half-section.

- The rim’s segment count determines angular steps. Keep the profile on one side of the axis. A tight inside bend can make the profile intersect itself even at large scale.

- For tiny faces group path and profile together, use a corner **Scale** grip at `100` or `1000`, open the group and sweep. Close it and scale by `0.01` or `0.001` respectively.
