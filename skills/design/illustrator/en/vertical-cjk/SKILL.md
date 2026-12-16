---
name: illustrator-vertical-cjk
title: "Keep dates upright in vertical CJK labels"
description: "Fit a two-digit date and a compact two-line note into live vertical East Asian type."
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

# Keep dates upright in vertical CJK labels

In a vertical label such as **第12期**, the digits should read left to right within one character space.

1. Enable **Show East Asian Options** in `Illustrator > Preferences > Type` (Windows `Edit > Preferences > Type`). Choose an East Asian OpenType font with vertical forms.
2. Under **Type (T)** choose **Vertical Type** and enter **第12期**. Select only **12**. Open `Window > Type > Character` and choose **Tate-chu-yoko** in the panel menu.

![A two-digit number in vertical text · Sideways digits · Tate-chu-yoko · upright pair](./assets/setup.svg)

3. Open **Tate-chu-yoko Settings** and adjust **Left/Right** and **Up/Down** to center the block between the two ideographs.
4. For a note such as **春季限定**, select the four characters and choose **Warichu** from the **Character** menu. Open **Warichu Settings**.
5. Start with **Lines 2**, **Scale 45%**. Adjust **Line Gap** until the pair of small lines fits within the main column. The note follows the surrounding text as it reflows.

![Fit a note inside one column · Full-size note · Warichu · two lines at 45%](./assets/result.svg)
