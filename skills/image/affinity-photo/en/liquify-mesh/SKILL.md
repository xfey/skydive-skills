---
name: affinity-photo-liquify-mesh
title: "Liquify meshes, freeze masks and reconstruction"
description: "Choose a live or applied deformation, protect fixed regions and reuse a saved mesh."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Liquify Persona", "Live Filters", "Freeze", "Push Forward", "Reconstruct Mesh"]
sources:
  - title: "Affinity Photo 2 · Warping using Liquify Persona"
    url: "https://affinity.help/photo2/en-US.lproj/pages/LiquifyPersona/liquify.html"
  - title: "Affinity Photo 2 · Masking in Liquify Persona"
    url: "https://affinity.help/photo2/en-US.lproj/pages/LiquifyPersona/liquify_masking.html"
  - title: "Affinity Photo 2 · Mesh panel"
    url: "https://affinity.help/photo2/en-US.lproj/pages/LiquifyPersona/liquify_panelMesh.html"
  - title: "Affinity Photo 2 · Liquify"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_liquify.html"
---

# Liquify meshes, freeze masks and reconstruction

Choose a live or applied deformation, protect fixed regions and reuse a saved mesh.

1. For editable warping use **Layer > New Live Filter Layer > Distort > Liquify** and finish with **Done**. Entering **Liquify Persona** directly and choosing **Apply** changes the pixel layer.

2. Paint protected regions with **Liquify Freeze Tool** and release them with **Liquify Thaw Tool**. **Liquify Push Forward** moves the mesh along the stroke. **⌥** (**Alt**) reverses supported tools.

![Liquify meshes, freeze masks and reconstruction · Freeze · Push Forward · Reconstruct Mesh](./assets/controls.svg)

3. Brush **Liquify Reconstruct** over a local distortion. For global control use **Mesh > Reconstruct Mesh**. 0% removes the warp, 100% retains it and higher values amplify it.

4. **Show Mesh** reveals displacement. **Save Mesh** and **Load Mesh** transfer the deformation. **Last Mesh** recalls the prior session and **Reset Mesh** clears the current displacement.
