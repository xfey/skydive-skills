---
name: figma-variable-themes
title: "Color variable aliases and mode inheritance"
description: "Reference base colors from semantic variables and resolve explicit and inherited modes through the layer hierarchy."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [variables, design tokens, aliases, dark mode, color system]
sources:
  - title: "Create and manage variables and collections"
    url: "https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections"
  - title: "Modes for variables"
    url: "https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables"
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
---

# Color variable aliases and mode inheritance

Aliases link values across variables. A mode selects a column within a collection. Multiple columns require a plan with multiple modes.

- **Variables → + Create variable → Color** stores a base color. Under **More options → Create collection**, create a separate collection for semantic roles such as surface and text.

- **New variable mode** adds a column initialized from the first mode. Name the columns, for example **Light** and **Dark**. The leftmost column supplies the default.

- Right-click a semantic value and choose **Create alias**. Pick a base color from **Libraries** for each mode. Editing a base value updates all aliases referencing it.

![Two modes resolve the same semantic roles to different base colors](./assets/aliases.svg)

- **Fill → Apply styles and variables** binds a semantic color. Choose the square variable swatch. Use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Select matching layers** to bind repeated layers together.

- **Appearance → Apply variable mode** sets a collection’s mode on a frame. **Auto** inherits the nearest explicit ancestor mode, then the page mode or collection default. A child override applies to its descendants.

![Identical bindings resolve differently through the parent’s mode](./assets/inheritance.svg)
