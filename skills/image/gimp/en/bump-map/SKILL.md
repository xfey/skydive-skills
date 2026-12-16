---
name: gimp-bump-map
title: "Bump Map height, lighting and relief"
description: "Shade one layer from a grayscale height field without moving its pixels."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Bump Map", "Height field", "Light angle", "Relief", "Filters"]
sources:
  - title: "GIMP 3.0 — Bump Map"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-bump-map.html"
  - title: "GIMP 3.0 — Layer Effects"
    url: "https://docs.gimp.org/3.0/en/gimp-using-layer-effects.html"
---

# Bump Map height, lighting and relief

Light and dark map values represent different heights. The apparent relief comes from lighting their slopes.

`Filters > Map > Bump Map`

1. Prepare an aligned grayscale map. Duplicate the destination because selecting an auxiliary input can force a merged result.
2. Open the height map selector and double-click the source layer. Use offsets to register the relief with the target.
3. Set azimuth for the light direction and elevation for its height. A low elevation emphasizes shallow slopes.

![Height field · Light angle · Relief](./assets/diagram.svg)

4. Increase depth gradually. Invert the map to swap raised and recessed features. Compare compensation for overall darkening.
5. Enable tiling for a repeating map. Check opposite edges before hiding the map layer in the final composite.
