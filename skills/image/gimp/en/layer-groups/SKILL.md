---
name: gimp-layer-groups
title: "Layer groups, pass through and shared masks"
description: "Control whether child blend modes interact with layers outside a folder."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["New Layer Group", "Pass through", "Group mask", "Opacity", "Layers"]
sources:
  - title: "GIMP 3.0 — Layer Groups"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-groups.html"
  - title: "GIMP 3.0 — Add Layer Masks"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-mask-add.html"
---

# Layer groups, pass through and shared masks

A group has its own opacity, mode and mask. Its bounds follow the combined extents of the children.

`Layer > New Layer Group`

1. Name the folder. Drop layers onto it and check their indentation before collapsing it.
2. Use **Normal** for an isolated composite. Children first blend against content inside the group.
3. Choose **Pass through** to let child modes interact with the backdrop below the group. Compare with a Multiply child.

![Children · Isolated group · Shared mask](./assets/diagram.svg)

4. Select the folder and use `Layer > Mask > Add Layer Masks` for a shared boundary. Individual masks still restrict their own layers.
5. Moving children can shrink group bounds and discard parts of the group mask. Move the entire folder to preserve registration.
