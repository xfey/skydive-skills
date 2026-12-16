---
name: indesign-compound-paths
title: "Pathfinder operations and compound path holes"
description: "Combine outlines by overlap or stacking order and correct the winding of a hole."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Pathfinder", "Compound Path", "Reverse Path", "Exclude Overlap"]
sources:
  - title: "Create compound shapes"
    url: "https://helpx.adobe.com/indesign/desktop/create-lines-and-shapes/combine-and-convert-paths/create-compound-shapes.html"
  - title: "Create compound paths"
    url: "https://helpx.adobe.com/indesign/desktop/create-lines-and-shapes/combine-and-convert-paths/create-compound-paths.html"
  - title: "Fill empty spaces in compound paths"
    url: "https://helpx.adobe.com/indesign/desktop/create-lines-and-shapes/combine-and-convert-paths/fill-empty-spaces-in-compound-paths.html"
  - title: "Break out compound paths"
    url: "https://helpx.adobe.com/indesign/desktop/create-lines-and-shapes/combine-and-convert-paths/break-out-compound-paths.html"
---

# Pathfinder operations and compound path holes

Pathfinder calculates new boundaries. A compound path shares fill and stroke across multiple subpaths.

1. **Overlap.** Select overlapping shapes and open `Window > Object & Layout > Pathfinder`. Add keeps the union. Intersect keeps only the common region. Exclude Overlap removes the shared region of two shapes.

2. **Stacking.** Subtract cuts the front shape out of the back one. Minus Back cuts the rear shape out of the front one. Change stacking order before subtracting to reverse the retained side.

![Intersect · Keep the shared area · Exclude Overlap · Keep only the outer regions](./assets/compound-paths.svg)

3. **Compound.** Select nested paths and choose `Object > Paths > Make Compound Path`. The backmost object supplies fill and stroke. One placed image or gradient can span the subpaths.

4. **Holes.** Select a point on the inner contour with Direct Selection (`A`) and choose `Object > Paths > Reverse Path` if the hole fills. Release Compound Path separates subpaths without reconstructing boundaries lost to subtraction.
