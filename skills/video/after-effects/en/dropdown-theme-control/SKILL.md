---
name: after-effects-dropdown-theme-control
title: "Dropdown Menu Control and expression indexing"
description: "Convert menu indices into text and RGBA values and expose one selector in Essential Graphics."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Dropdown Menu Control", "expressions", "themes", "Essential Graphics"]
sources:
  - title: "Use expressions to create drop-down lists in Motion Graphics templates"
    url: "https://helpx.adobe.com/after-effects/desktop/motion-graphics/expressions-to-create-dropdown-lists/create_dropdowns_using_expressions.html"
  - title: "Create Motion Graphics templates with Essential Graphics panel"
    url: "https://helpx.adobe.com/after-effects/desktop/motion-graphics/work-with-motion-graphics-templates/creating-motion-graphics-templates.html"
---

# Dropdown Menu Control and expression indexing

The menu returns a number starting at one. Arrays start at zero, so both expressions subtract one.

1. Apply `Effect > Expression Controls > Dropdown Menu Control` to a text layer. Rename the effect `State`. Click **Edit** and define three entries in the same order as the arrays below.

2. **Option-click** (Windows **Alt-click**) the **Source Text** stopwatch and enter `["A","B","C"][effect("State")(1).value-1]`. Replace the three strings with the text to return.

![Menu index · 1 • A · 2 • B · 3 • C](./assets/diagram.svg)

3. Apply `Effect > Generate > Fill` on the same layer. For **Color** use `[[1,0.3,0.2,1],[0.2,0.8,1,1],[0.6,1,0.5,1]][effect("State")(1).value-1]`. Each entry contains red, green, blue and alpha in **0–1** units.

4. Switch **Menu** through all three positions. Renaming an item preserves its index. Reordering or adding separators changes which array element is addressed.

5. In `Window > Essential Graphics` select the comp as **Primary**. Drag the **Menu** property into the panel so editors can change both values together.
