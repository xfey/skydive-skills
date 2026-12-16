---
name: sketchup-ifc-exchange
title: "IFC classification and spatial hierarchy"
description: "Assign an IFC type, choose the tag mapping and control spatial structure on export."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["IFC", "Classifier", "Spatial Hierarchy", "IFC4"]
sources:
  - title: "SketchUp · Importing and Exporting IFC Files"
    url: "https://help.sketchup.com/en/importing-and-exporting-ifc-files"
  - title: "SketchUp · Classifying Objects in SketchUp"
    url: "https://help.sketchup.com/en/sketchup/classifying-objects-sketchup"
  - title: "SketchUp · Importing, Exporting, and Deleting Classifications"
    url: "https://help.sketchup.com/en/sketchup/importing-exporting-and-deleting-classifications"
---

# IFC classification and spatial hierarchy

Select a component → **Entity Info → Advanced Attributes → Type** or choose a schema and class in the **Classifier** toolbar. Load a missing classification system in **Window → Model Info → Classifications**.

- Clicking with Classifier normally changes all instances of the definition. Hold **Shift** while applying to limit the type to the clicked object. Use **Type → Undefined** to remove it.

- **File → Import → IFC → Options** offers **Preserve Drawing Origin**. Choose **Use IFC Classes**, **Use IFC Layers** or **Don’t Create Tags** to control how imported objects are organized.

![Component → IFC class · Standard spatial hierarchy](./assets/controls.svg)

- Use **File → Export → 3D Model → IFC File → Options**. SketchUp 2026 supports IFC2x3 and IFC4 on both desktop platforms. Earlier Mac releases offer IFC4 for export.

- **Standard IFC Spatial Hierarchy** can add missing IfcProject, IfcSite and IfcBuilding containers. Inspect the Outliner first when the receiving model already specifies a hierarchy.

- Choose **Tessellation** for faceted representation or **Body** for body geometry where supported. Set selected-only and hidden-geometry options separately to control delivery scope.
