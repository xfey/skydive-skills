---
name: illustrator-vertical-cjk
title: "Vertical East Asian type: Tate-chu-yoko and Warichu settings"
description: "Tate-chu-yoko sets short runs horizontally inside vertical type, while Warichu splits inline annotations into smaller lines."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Tate-chu-yoko, Warichu, vertical type, East Asian]
sources:
  - title: "Set up East Asian type options"
    url: "https://helpx.adobe.com/illustrator/desktop/design-with-text/fonts-and-scripts/set-up-east-asian-type-options.html"
  - title: "Format East Asian characters in vertical text"
    url: "https://helpx.adobe.com/illustrator/desktop/design-with-text/edit-format-text/format-east-asian-characters-in-vertical-text.html"
---

# Vertical East Asian type: Tate-chu-yoko and Warichu settings

Both settings apply to selected characters. They remain part of the parent text and move with it during reflow.

1. **Enable controls.** If missing, open `Illustrator > Preferences > Type` (Windows `Edit > Preferences > Type`) and enable **Show East Asian Options**. Choose an East Asian OpenType font.
2. **Set horizontal runs.** Hold **Type (T)** and choose **Vertical Type**. Select a short run such as two digits. In the `Window > Type > Character` panel menu select **Tate-chu-yoko**.

![A two-digit number in vertical text · Sideways digits · Tate-chu-yoko · upright pair](./assets/setup.svg)

3. **Center the block.** In **Tate-chu-yoko Settings**, adjust **Left/Right** across the column and **Up/Down** along it. Tracking changes the spacing between characters inside the block.
4. **Split a note.** Select the annotation, choose **Warichu** from the Character panel menu and open **Warichu Settings**. **Lines** sets the number of sublines. **Scale** is relative to the parent type size.
5. **Fit the width.** Try **2 lines at 45%**. The two type sizes total 90% of the parent size before spacing. Adjust **Line Gap** and alignment to fit the available column width.

![Fit a note inside one column · Full-size note · Warichu · two lines at 45%](./assets/result.svg)
