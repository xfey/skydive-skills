---
name: blender-grease-pencil-line-art
title: "Ink a 3D object with Grease Pencil Line Art"
description: "Extract camera-visible contours and creases, control occlusion levels and bake editable strokes."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Grease Pencil", "Line Art", "contours", "occlusion", "NPR"]
sources:
  - title: "Blender 4.5 · Line Art Modifier"
    url: "https://docs.blender.org/manual/en/4.5/grease_pencil/modifiers/generate/line_art.html"
---

# Ink a 3D object with Grease Pencil Line Art

A product turntable benefits from a clean silhouette and selective interior lines. The active camera determines the result.

1. Frame the mesh with the active camera. Select the mesh in Object Mode and use **Shift+A → Grease Pencil → Object Line Art** to create the stroke object.
2. Select the new Grease Pencil object. In **Modifiers → Line Art** confirm **Source Type → Object**, the original mesh, destination **Layer** and stroke **Material**.
3. Under **Edge Types** keep **Contour** alone first. Enable **Crease** and try **Crease Threshold 110°** to include right-angle folds while suppressing shallow bevel seams.

![Edge types · Contour · Contour + crease](./assets/setup-ink.svg)

4. Disable **Range** in **Occlusion** and set **Level 0** for visible lines. Level **1** selects lines hidden behind exactly one surface, useful for a separate technical overlay.
5. For hidden lines duplicate the modifier, enable **Use Cache** on the second one and route it to a different layer and lighter stroke material. Leave the first at level 0.
6. Set the scene range to the shot and click **Bake Line Art**. Blender disables the baked modifiers. Keep hand-drawn corrections on another object because clearing a bake can remove strokes on those frames.

![Line visibility · Level 0 · visible · Level 1 · one blocker](./assets/result-occlusion.svg)
