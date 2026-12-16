---
name: unreal-engine-material-instances
title: "Material Instance overrides and shader permutations"
description: "Expose artist controls once and inherit defaults through a parent chain."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Material Instance", "Scalar Parameter", "Static Switch"]
sources:
  - title: "Epic Games · Creating and Using Material Instances in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-and-using-material-instances-in-unreal-engine?application_version=5.6"
---

# Material Instance overrides and shader permutations

**Material Graph → right-click expression → Convert to Parameter**

Expose artist controls once and inherit defaults through a parent chain.

- Hold **S** and click for Scalar Parameter or **V** and click for Vector Parameter. Give controls unique names and set Group and Sort Priority.

- Convert Texture Sample to a texture parameter. Keep the replacement sampler compatible. Apply and save the parent material.

- Right-click the asset → **Create Material Instance**. Open it and check a parameter to override the inherited value. Clear the checkbox to follow **Parent** again.

![Scalar / Live value · Vector / Live tint · Static switch / Compile](./assets/controls.svg)

- Create another instance from the child. Scalar, vector and compatible texture edits update without shader recompilation and flow to descendants without local overrides.

- **Static Switch Parameter** selects a branch at compile time. Changing it can compile a new permutation. With n independent switches up to 2ⁿ combinations exist.
