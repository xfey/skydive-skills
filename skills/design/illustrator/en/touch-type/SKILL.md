---
name: illustrator-touch-type
title: "Variable fonts and Touch Type: axes, glyph transforms and kerning"
description: "Variable font axes adjust a text range, and Touch Type transforms individual characters without outlining the text."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Touch Type, variable fonts, kerning, tracking]
sources:
  - title: "Find, apply, and adjust variable fonts"
    url: "https://helpx.adobe.com/illustrator/desktop/design-with-text/fonts-and-scripts/find-apply-and-adjust-variable-fonts.html"
  - title: "Add text in Illustrator with Type, Area Type, and Touch Type tools"
    url: "https://helpx.adobe.com/illustrator/desktop/design-with-text/add-manage-text/add-text-illustrator-text-tools.html"
  - title: "Adjust kerning and tracking"
    url: "https://helpx.adobe.com/illustrator/desktop/design-with-text/edit-format-text/adjust-kerning-and-tracking.html"
  - title: "Default keyboard shortcuts for Illustrator"
    url: "https://helpx.adobe.com/illustrator/desktop/get-started/preferences-and-settings/default-keyboard-shortcuts-for-illustrator.html"
---

# Variable fonts and Touch Type: axes, glyph transforms and kerning

Use the font’s own width and weight designs to fit a range. Apply individual transforms after setting the axes because glyph widths can change.

1. **Find a variable font.** Select editable text and open `Window > Type > Character` (**Cmd+T**, Windows **Ctrl+T**). Filter the font menu by **Font Technology > Variable**.
2. **Adjust axes.** Click **Variable Font**. Use **Width** for horizontal fit and **Weight** for stroke density. Available axes and numeric limits depend on the font.

![Variable font · Width axis · Original width · Reduced width](./assets/setup.svg)

3. **Transform one character.** With **Touch Type (Shift+T)** click a glyph. Drag inside its box to move it. Drag the circular handle above it to rotate.
4. **Scale.** Drag the upper-right handle for proportional scaling. The upper-left handle changes height and the lower-right handle changes width. Adjacent characters reflow.
5. **Adjust pairs.** Use **Type (T)** to place the insertion point between characters. Press **Option+←/→** (Windows **Alt+←/→**) for kerning. With a range selected the same keys adjust tracking.

![Touch Type · individual transforms · Drag to move, top handle to rotate · Adjust both adjacent pairs](./assets/result.svg)
