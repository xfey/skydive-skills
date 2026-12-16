---
name: blender-multires-face-sets
title: "Sculpt panel seams with Multiresolution and Face Sets"
description: "Split armor by material, isolate a panel and separate broad silhouette edits from fine seam detail."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["sculpting", "Multiresolution", "Face Sets", "armor"]
sources:
  - title: "Blender 4.5 · Multiresolution Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/multiresolution.html"
  - title: "Blender 4.5 · Face Sets"
    url: "https://docs.blender.org/manual/en/4.5/sculpt_paint/sculpting/editing/face_sets.html"
  - title: "Grant Abbitt · Blender Character Creator for Video Games"
    url: "https://www.gamedev.tv/courses/blender4-character-creator"
---

# Sculpt panel seams with Multiresolution and Face Sets

Use a quad base with separate material assignments on adjacent plates. Each subdivision quadruples the face count.

1. Finalize topology first. On the mesh add `Modifiers → Multiresolution` ahead of any geometry-generating modifiers. Click **Subdivide** twice.
2. Enter Sculpt Mode. Choose `Face Sets → Initialize Face Sets → By Materials`. Material slots now define the colored regions. Use **By UV Seams** instead for an existing UV split.
3. Hover the desired plate and press **Shift+H** to isolate its face set. Use **Option+H** (Windows **Alt+H**) to reveal everything after shaping the panel.

![Working area · Material boundaries · Isolated plate](./assets/setup-sets.svg)

4. Use **Sculpt 1** and a large Grab brush for the silhouette. Switch between levels with **Option+1 / 2** (Windows **Alt+1 / 2**).
5. In Object Mode subdivide once more. Return to **Sculpt 3** for narrow grooves. Keep the groove several mesh edges wide to avoid stair steps.
6. Set **Levels Viewport 1**, **Render 3** to keep layout light while retaining detail in **F12**. If the groove disappears only in the render, inspect the Render level.

![Detail budget · Level 1 / silhouette · Level 2 / panel lip · Level 3 / grooves](./assets/result-stack.svg)
