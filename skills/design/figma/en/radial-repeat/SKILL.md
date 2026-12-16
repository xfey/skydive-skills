---
name: figma-radial-repeat
title: "Radial repeat and editable transform groups"
description: "Adjust repetition count and spacing in Figma Draw and expand a live transform into independent layers."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Figma Draw, radial repeat, transforms, gap]
sources:
  - title: "Create patterns with transforms"
    url: "https://help.figma.com/hc/en-us/articles/31440427042839-Create-patterns-with-transforms"
  - title: "Create an orange illustration using transforms, effects, and text on a path"
    url: "https://help.figma.com/hc/en-us/articles/32588834922391-Create-an-orange-illustration-using-transforms-effects-and-text-on-a-path"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Radial repeat and editable transform groups

A transform group retains the original layers. Editing a source layer updates each occurrence.

- Switch the toolbar to **Draw**. Select the layer or group to repeat. Group multiple source layers with **Cmd+G** (Windows **Ctrl+G**) if they should repeat as one unit. **Group selection** in Quick Actions **Cmd+K** (Windows **Ctrl+K**) also creates a single source group.

- Choose **Additional transform modifier → Radial repeat**. Use **Linear repeat** for repetitions along a single axis.

- Open the transform settings. **Count** sets the number of repetitions and **Gap** adjusts separation. For a full rotation, the angular interval is **360° ÷ Count**.

![The source remains editable until the transform is expanded into separate layers](./assets/radial-repeat.svg)

- Expand the group in **Layers** to edit the source. Objects that should occur only once belong outside the transform group.

- Use **Cmd+D** (Windows **Ctrl+D**) to retain an editable copy. Choose **Apply transforms to selection** to create real layers for individual overrides.
