---
name: blender-copy-transforms-spaces
title: "Copy Transforms spaces, mix order and shear"
description: "Read a target in one space and apply it before, after or instead of the owner transform."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Copy Transforms", "World Space", "Local Space", "Constraints"]
sources:
  - title: "Blender 4.5 · Copy Transforms Constraint"
    url: "https://docs.blender.org/manual/en/4.5/animation/constraints/transform/copy_transforms.html"
  - title: "Blender 4.5 · Common"
    url: "https://docs.blender.org/manual/en/4.5/animation/constraints/interface/common.html"
  - title: "Blender 4.5 · Stack"
    url: "https://docs.blender.org/manual/en/4.5/animation/constraints/interface/stack.html"
---

# Copy Transforms spaces, mix order and shear

A constraint reads the target in Target Space, then interprets the result in Owner Space.

- Choose **Object Constraints → Add Object Constraint → Copy Transforms**. For a pose bone use **Bone Constraints** in Pose Mode. Select the target object and the bone when targeting an armature.

- Set both spaces to **World Space**, **Mix → Replace**, **Influence 1** for matching world transforms even with different parents.

- Use **Local Space** on both sides to transfer local motion between corresponding parent frames. Different parent or bone rest orientations change the resulting world direction.

![Target T and owner O](./assets/controls.svg)

- **Before Original (Full)** treats the target as a parent. **After Original (Full)** treats it as a child. Rotation and nonuniform scale can introduce shear in full matrix multiplication.

- **Remove Target Shear** cleans the converted target before mixing. Use split channels for independent channel combination. A lower Replace constraint can overwrite all earlier transforms.
