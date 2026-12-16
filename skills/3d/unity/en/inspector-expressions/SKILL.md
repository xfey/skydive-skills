---
name: unity-inspector-expressions
title: "Inspector expressions and multi-selection ramps"
description: "Offset mixed values, distribute coordinates evenly or generate per-object variation in numeric fields."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Inspector", "Numeric Fields", "Multi-edit", "Linear Ramp"]
sources:
  - title: "Unity 6 · Use numeric field expressions"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/InspectorNumericFields.html"
  - title: "Unity 6 · Inspect items"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/InspectorItems.html"
---

# Inspector expressions and multi-selection ramps

**Hierarchy → multi-select → Inspector → Transform → Position**

Offset mixed values, distribute coordinates evenly or generate per-object variation in numeric fields.

- Use **⌘** (Ctrl) + click for separate objects or Shift-click a range. A dash in a shared numeric field indicates differing values.

- Enter a calculation such as `360/8` in Rotation Y. Press **Return** (Enter) or leave the field. The result replaces every selected value.

- To preserve differences enter `+=2` in Position X. Each object moves two local units. Use `*=0.5` to halve each existing value.

![+=2 Keep spacing · L(−4,4) Even spacing · R(−4,4) Random samples](./assets/controls.svg)

- Use `L(-4,4)` on five objects to assign −4, −2, 0, 2 and 4. Both endpoints are included. A shared parent keeps local coordinates comparable.

- Use `R(-4,4)` to draw a separate value per object. Commit again to resample. **⌘Z** (Ctrl+Z) restores the previous set.

- For scale expressions across several objects turn off **Constrain Proportions** first. Fields with limits can clamp calculated results.
