---
name: sketchup-layout-references
title: "Send to LayOut and linked SKP references"
description: "Create linked viewports, refresh changed models and repair moved file references."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["LayOut", "Send to LayOut", "References", "Relink"]
sources:
  - title: "SketchUp · Exporting a SketchUp Model to LayOut"
    url: "https://help.sketchup.com/en/sketchup/sending-sketchup-model-layout"
  - title: "LayOut · Importing a SketchUp Model"
    url: "https://help.sketchup.com/en/layout/importing-sketchup-model"
  - title: "LayOut · Managing Changes to SketchUp Files"
    url: "https://help.sketchup.com/en/layout/managing-model-references"
---

# Send to LayOut and linked SKP references

In SketchUp choose **File → Send to LayOut**, save the SKP when prompted and choose a LayOut template. LayOut inserts a viewport on the new sheet.

- In an existing LayOut document use **File → Insert** and select an SKP. Copy a viewport to show several scenes of the same referenced model on one page.

- Right-click the viewport → **Open with SketchUp** to edit the source. Save in SketchUp. Back in LayOut, right-click → **Update Model Reference** if the view is out of date.

![Send to LayOut  ·  one viewport · One SKP  ·  two linked views](./assets/controls.svg)

- **Window → Document Setup → References** shows filenames and status. **Update** refreshes a changed file. **Relink** points a missing or renamed reference to its new path.

- A reference-level change affects all viewports using that reference. For just one view use that viewport’s **SketchUp Model → Link** control to change the linked model independently.

- **Unlink** drops the external connection. **Purge** removes unused references. **Render** redraws a viewport from its current model data and settings, so update the reference before rendering revisions.
