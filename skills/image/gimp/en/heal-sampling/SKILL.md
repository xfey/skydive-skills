---
name: gimp-heal-sampling
title: "Heal texture transfer and boundary control"
description: "Transfer local texture while adapting it to the destination surroundings."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Heal", "Sample", "Texture", "Blended edge", "Paint & Type"]
sources:
  - title: "GIMP 3.0 — Heal"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-heal.html"
  - title: "GIMP 3.0 — Clone"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-clone.html"
---

# Heal texture transfer and boundary control

Healing accounts for pixels around the destination. Crossing a strong boundary can pull the wrong tone into a repair.

`Tools > Paint Tools > Heal` · **H**

1. Work on a duplicate or enable merged sampling on a separate transparent retouch layer.
2. **Cmd**-click (Windows/Linux **Ctrl**-click) a clean source with matching texture scale and orientation.
3. Set the brush just wider than the affected patch. Dab once and inspect the tonal transition at **100%**.

![Sample · Texture · Blended edge](./assets/diagram.svg)

4. Use short strokes with fresh samples for irregular regions. Keep both the sample footprint and brush clear of unrelated edges.
5. If a sharp line smears, reconstruct its shape with Clone (**C**) first. Heal only the texture transitions alongside it.
