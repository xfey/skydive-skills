---
name: gimp-displace-map
title: "Displace maps and coordinate modes"
description: "Translate grayscale variation into horizontal, vertical or polar distortion."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Displace", "Signed map", "Regular grid", "Displaced grid", "Filters"]
sources:
  - title: "GIMP 3.0 — Displace"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-displace.html"
  - title: "GIMP 3.0 — Layer Effects"
    url: "https://docs.gimp.org/3.0/en/gimp-using-layer-effects.html"
---

# Displace maps and coordinate modes

The map controls signed displacement. Middle gray is near neutral, with black and white acting in opposite directions.

`Filters > Map > Displace`

1. Prepare maps at the target dimensions. Duplicate the target because the auxiliary inputs can require merging.
2. Choose Cartesian mode. Click each image selector to assign horizontal and vertical maps independently.
3. Set one amount to zero to isolate the other axis. Try **5–15 px** on the active axis and reverse the sign to reverse direction.

![Signed map · Regular grid · Displaced grid](./assets/diagram.svg)

4. Blur the map for smooth bends. Hard map edges create abrupt shifts. Choose wrapping only when opposite boundaries should meet.
5. Switch to polar mode for radial and angular displacement. Reposition the center before increasing angular distortion.
