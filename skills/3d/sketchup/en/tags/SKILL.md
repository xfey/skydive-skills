---
name: sketchup-tags
title: "Untagged geometry, tag folders and dashes"
description: "Keep visibility separate from geometry and inspect assignments with Color by Tag."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Tags", "Untagged", "Tag Folders", "Color by Tag", "Dashes"]
sources:
  - title: "SketchUp · Controlling Visibility with Tags"
    url: "https://help.sketchup.com/en/sketchup/controlling-visibility-tags"
  - title: "SketchUp · Applying Dashed Lines to Tags"
    url: "https://help.sketchup.com/en/sketchup/applying-dashed-lines-layers"
  - title: "SketchUp · Creating Scenes"
    url: "https://help.sketchup.com/en/sketchup/creating-scenes"
---

# Untagged geometry, tag folders and dashes

**Window → Tags** (Windows **Window → Default Tray → Tags**) manages visibility. Older versions call these Layers. Leave the active pencil on **Untagged**.

- Draw all raw edges and faces on Untagged. Assign organizational tags only to closed groups and components. Loose geometry on different tags still intersects and sticks.

- Click **Add Tag**, name it, then select a container and set **Entity Info → Tag**. For many objects pick a tag and use the **Tag** tool on the closed objects.

![Tag the group  ·  raw edges inside · Color by Tag](./assets/controls.svg)

- Use **Add Tag Folder** and drag tags into it. A folder’s eye gates its children together. Restore the folder before diagnosing an apparently visible tag.

- **Color by Tag** substitutes tag swatches for surface colors on screen. Toggle it off to see materials again. Use contrasting swatches to locate a mistagged object.

- Choose a pattern under **Dashes** and enable **Styles → Edit → Edge Settings → Dashes**. Save **Visible Tags** with scenes for alternate visibility combinations.
