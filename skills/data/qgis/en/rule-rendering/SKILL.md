---
name: qgis-rule-rendering
title: "Rule-based symbols, nested filters and scale visibility"
description: "Layer multiple symbol rules and distinguish rule scale ranges from layer visibility limits."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Rule-based", "ELSE", "Scale Dependent Visibility", "Filter"]
sources:
  - title: "QGIS 3.44 · Vector layer properties"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/vector_properties.html#rule-based-renderer"
---

# Rule-based symbols, nested filters and scale visibility

Every matching sibling rule can draw. A feature may receive several symbols at one scale.

1. Press **F7 → Symbology** and choose **Rule-based**. Add a rule with **+**, give it a legend label, set a **Filter** such as `"value" >= 10` and edit its symbol.

2. Drag a rule below a parent to restrict it to features passing the parent test. Disable the parent symbol when the parent should act only as a filter.

![Rule evaluation](./assets/controls.svg)

3. Choose **Else** for features that match no other active rule at this level. Set a scale range on a detail rule to keep the base symbol at smaller scales.

4. **Layer Properties → Rendering → Scale Dependent Visibility** gates the entire layer. With minimum 1:50000 exclusive and maximum 1:1000 inclusive, 1:10000 and 1:1000 draw, 1:50000 does not.

5. In the scale selector, use the canvas button to capture the current scale as a limit. Its dropdown also offers map scales from print layouts.
