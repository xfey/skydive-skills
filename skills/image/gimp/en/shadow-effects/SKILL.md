---
name: gimp-shadow-effects
title: "Drop Shadow offsets and expandable bounds"
description: "Position a soft shadow from alpha and prevent clipping at layer edges."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Drop Shadow", "Silhouette", "Offset", "Soft shadow", "Filters"]
sources:
  - title: "GIMP 3.0 — Drop Shadow"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-drop-shadow.html"
  - title: "GIMP 3.0 — Long Shadow"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-long-shadow.html"
  - title: "GIMP 3.0 — Layer Effects"
    url: "https://docs.gimp.org/3.0/en/gimp-using-layer-effects.html"
---

# Drop Shadow offsets and expandable bounds

The shadow follows nontransparent pixels. An opaque full-size layer casts a rectangle.

`Filters > Light and Shadow > Drop Shadow`

1. Isolate the intended shape on transparency. Leave Merge Filter off to keep the shadow attached as an effect.
2. Unlink X and Y offsets. Positive X moves right and positive Y down. Set both to zero for a centered halo.
3. Grow expands the source silhouette before blurring. Increase blur radius for softness and lower opacity for a lighter shadow.

![Silhouette · Offset · Soft shadow](./assets/diagram.svg)

4. Allow output expansion when available. Enlarge the canvas separately if the shadow must extend beyond its current frame.
5. For a continuous extrusion choose `Filters > Light and Shadow > Long Shadow`. Adjust angle, length and fading style independently.
