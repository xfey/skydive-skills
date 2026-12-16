---
name: sketch-component-variants
title: "Variant properties and conflicts"
description: "Combine existing sources without losing instances and identify duplicate property combinations."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["variants", "properties", "conflicts", "matching layers"]
sources:
  - title: "Variants"
    url: "https://www.sketch.com/docs/components-and-styles/variants/"
  - title: "Components"
    url: "https://www.sketch.com/docs/components-and-styles/components/"
  - title: "Ghent (2026.4)"
    url: "https://www.sketch.com/changelog/ghent/"
---

# Variant properties and conflicts

In **Sketch 2026.4+**, select one component source and use **Add Variant** (⌘Y). The same key on ordinary layers creates a component.

- Select multiple sources for **Combine as Variants** (⌘Y). Existing instances stay linked. Slash-separated names help Sketch infer properties.

- Under **Inspector → Properties** name each dimension and assign its values. Press **⌘Return** while editing a value to add another below.

![Three unique state and size pairs plus a duplicate](./assets/component-variants.svg)

- Exactly two values such as **On** and **Off** produce a toggle. Changing a canvas pill assigns a value to one variant, renaming that value affects all uses.

- Click the Inspector issue count. Fill in **Incomplete** values and resolve **Conflicts** by making each combination unique. Remove unused values separately.

- Insert the component once and switch variants via instance properties. To edit a common child across variants select it in one variant and press **⇧⌘M**. Matching uses name and hierarchy, or Text Style for auto-named text.
