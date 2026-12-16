---
name: blender-multires-face-sets
title: "Multiresolution sculpt levels and Face Set isolation"
description: "Separate viewport, sculpt and render levels and constrain brush edits to visible face sets."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["sculpting", "Multiresolution", "Face Sets", "visibility"]
sources:
  - title: "Blender 4.5 · Multiresolution Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/multiresolution.html"
  - title: "Blender 4.5 · Face Sets"
    url: "https://docs.blender.org/manual/en/4.5/sculpt_paint/sculpting/editing/face_sets.html"
  - title: "Grant Abbitt · Blender Character Creator for Video Games"
    url: "https://www.gamedev.tv/courses/blender4-character-creator"
---

# Multiresolution sculpt levels and Face Set isolation

Each subdivision splits a quad into four faces. Face sets partition the surface without splitting vertices.

- Finalize topology first. On the mesh add `Modifiers → Multiresolution` before modifiers that change topology. Click **Subdivide** twice.

- Enter Sculpt Mode. Choose `Face Sets → Initialize Face Sets → By Materials`. Material slots now define the colored regions. Use **By UV Seams** instead for an existing UV split.

- Hover a face set and press **Shift+H** to isolate it from a fully visible mesh. **H** hides the hovered set. **Option+H** (Windows **Alt+H**) reveals all.

![Working area · Material boundaries · Isolated set](./assets/setup-sets.svg)

- Use **Sculpt 1** and a large Grab brush for the silhouette. Switch between levels with **Option+1 / 2** (Windows **Alt+1 / 2**).

- Subdivide again in Object Mode for finer detail. At **Sculpt 3** keep the smallest features several edges wide to avoid stepping.

- Set **Levels Viewport 1**, **Render 3** for a lighter Object Mode display while preserving the highest of three levels at **F12**.

![Detail budget · Level 1 / silhouette · Level 2 / edges · Level 3 / detail](./assets/result-stack.svg)
