---
name: figma-variable-type
title: "Variable font axes and text style reuse"
description: "Adjust width, weight and optical size through the font’s supported axes and reuse the settings in a text style."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [variable fonts, width axis, weight, typography]
sources:
  - title: "Use variable fonts"
    url: "https://help.figma.com/hc/en-us/articles/5579502031511-Use-variable-fonts"
  - title: "Create and apply text styles"
    url: "https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Variable font axes and text style reuse

A variable font exposes a continuous range of values. The available axes and their limits are defined by the font.

- Select a text layer. Choose the variable version of the font, then open **Typography → Type settings → Variable**. Static faces lack this tab. Use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Select all with same font** to find layers that can share axis settings.

- **Weight** adjusts stroke thickness. **Width** adjusts glyph proportions at the same font size. Use sliders for visual tuning or enter a value for consistency.

- Use a fixed text width with **Auto height** to see wrapping changes. Duplicate the layer with **Cmd+D** (Windows **Ctrl+D**) to compare axis combinations.

![Width changes while the cap height stays constant](./assets/variable-type.svg)

- Use **Optical size** where available to tune detail at the intended reading size. Weight and optical adjustments can alter character advances, so recheck line breaks.

- Open the **Typography** style picker, click **+**, name the style and click **Create style**. Apply it from the same picker on other text layers.
