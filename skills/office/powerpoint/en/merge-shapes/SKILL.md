---
name: powerpoint-merge-shapes
title: "Merge Shapes and selection order"
description: "Use Boolean operations to cut holes, isolate overlaps or produce individually editable pieces."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Merge Shapes, Union, Combine, Fragment, Intersect, Subtract]
sources:
  - title: "Draw a picture by combining and merging shapes | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/draw-a-picture-by-combining-and-merging-shapes"
---

# Merge Shapes and selection order

Select the base shape A first, then Shift-click cutter B. Duplicate the pair with ⌘D (Windows Ctrl+D) before merging if the source paths must remain editable.

1. Open `Shape Format > Merge Shapes`. **Union** joins both outlines into one silhouette. **Combine** removes the overlap from the filled area and keeps both outer regions in one shape.

2. **Fragment** splits along every intersection. Click away, then select a piece to move or delete it. **Intersect** keeps only the shared area.

![Union (A ∪ B) · Combine (A △ B) · Fragment (3 pieces) · Intersect (A ∩ B) · Subtract (A − B)](./assets/merge-shapes.svg)

3. **Subtract** keeps A minus B. Reverse selection to keep the opposite side. A fully enclosed B makes a hole. The first shape normally supplies the result’s formatting.

4. `Arrange > Group` preserves separate members. A merged outline has no such members to ungroup. Use **Edit Points** to change the resulting path.

5. For a centered cutout, select both shapes and choose **Align Selected Objects** before **Align Center** and **Align Middle**. Reselect the outer shape first before subtracting.
