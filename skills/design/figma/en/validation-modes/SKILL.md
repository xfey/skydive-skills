---
name: figma-validation-modes
title: "Mixed variable types and local mode overrides"
description: "Synchronize color, text and visibility with one collection mode while keeping sibling instances independent."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [form validation, Boolean variables, string variables, error state]
sources:
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
  - title: "Modes for variables"
    url: "https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables"
  - title: "Create and manage variables and collections"
    url: "https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections"
  - title: "3 reasons to use variables for validation styling (instead of variants)"
    url: "https://www.alicepackarddesign.com/blog/reasons-to-use-variables-for-validation-styling"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Mixed variable types and local mode overrides

A mode selects an entire column of values, including variables of different types. This requires a collection supporting multiple modes.

- In **Variables → More options → Create collection** add **Color**, **String** and **Boolean** variables. Create a second column with **New variable mode**.

- Set each mode’s color, string and visibility together. For validation states, a hidden message uses **false** and a visible message uses **true**.

- Bind **Color** in **Stroke → Libraries** and **String** in **Text → Apply variable**. Keep both bound layers inside the same parent.

![The same mode changes stroke color and reveals a bound text layer](./assets/validation-modes.svg)

- Right-click the visibility icon under **Appearance** and select the **Boolean**. In Auto Layout, a hidden child releases its space. Use **Hug contents** to shrink the parent. Add Auto Layout to the shared parent with **Shift+A** or Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Add auto layout**.

- Apply **Appearance → Apply variable mode** to the nearest shared parent. Leave its children on **Auto**. Sibling frames can resolve the same collection in different modes.
