---
name: sketchup-component-files
title: "Save As, Reload and component replacements"
description: "Update a shared definition from an SKP file without losing instance placement."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Save As", "Reload", "Replace Selected", "SKP"]
sources:
  - title: "SketchUp · Sharing Components"
    url: "https://help.sketchup.com/en/sketchup/sharing-components"
  - title: "SketchUp · Entity Context Menus"
    url: "https://help.sketchup.com/en/context-menu-items-entities"
  - title: "SketchUp · Changing a Single Component Instance"
    url: "https://help.sketchup.com/en/sketchup/changing-single-component-instance"
  - title: "SketchUp · Replacing Components"
    url: "https://help.sketchup.com/en/sketchup/replacing-components"
---

# Save As, Reload and component replacements

Right-click a closed component → **Save As** (newer menus **Save Out → To Device**) to write the definition as a separate SKP. The file uses the component’s own origin.

- When editing that file, keep the axes and insertion point consistent. A shifted origin displaces the replacement at every existing insertion, even if its dimensions are unchanged.

- In the host model right-click an instance → **Reload** and choose the revised SKP. This explicitly replaces the in-model definition. Saving the external SKP alone leaves the host unchanged.

![Save As  ·  local origin · Reload  ·  linked instances](./assets/controls.svg)

- Linked instances retain individual positions, rotations and scale factors. An instance scaled to 2× still doubles the dimensions of the incoming geometry.

- To replace just one instance, use **Make Unique** first. To use a definition already loaded, select target instances, then right-click its thumbnail in **Components → In Model → Replace Selected**.
