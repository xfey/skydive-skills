---
name: sketch-color-tints
title: "Color Variables, presets and Tints"
description: "Link swatches, preserve opacity during replacement and recolor nested components with a solid Tint."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Color Variables", "global swatches", "document presets", "Tint"]
sources:
  - title: "Color Variables"
    url: "https://www.sketch.com/docs/components-and-styles/color-variables/"
  - title: "The Color Panel"
    url: "https://www.sketch.com/docs/components-and-styles/styling/the-color-panel/"
  - title: "Tints"
    url: "https://www.sketch.com/docs/components-and-styles/styling/tints/"
---

# Color Variables, presets and Tints

Open an **Inspector color well**, choose a solid color, add a Color Variable, name it and click **Add**. Local variables sync within this document. Share them through a Library.

- Open **Variables** for linked swatches. For gradient swatches, open the Color panel’s preset list. A **document preset** stays in the file, a **global preset** is available across files on this Mac.

- With the eyedropper (⌃C) over a linked color, **⇧**-click to apply the variable itself. In the picker use **Edit → Update** for local variables or Control-click → **Open in Library** for shared ones.

![A variable changes hue while a tint retains three distinct opacity levels](./assets/color-tints.svg)

- **Edit → Find and Replace Color** remaps existing colors. Select a variable in **Replace with** and enable **Preserve original opacity** to keep different alpha values.

- For a group, frame, graphic or instance use **Inspector → Effects → Tint**. Choose a solid color. Borders and partially transparent areas retain their relative coverage.

- Apply a default Tint to a nested instance inside its parent source. The parent instance then exposes the tint as a color override in the Inspector.
