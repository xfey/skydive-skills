---
name: indesign-cjk-composition
title: "Kinsoku, Mojikumi and vertical composition"
description: "Keep punctuation off prohibited line edges and adjust spacing or numeral orientation in CJK type."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Kinsoku", "Mojikumi", "Vertical Type", "Tate-chu-yoko"]
sources:
  - title: "Use Kinsoku settings"
    url: "https://helpx.adobe.com/indesign/desktop/language-and-proofing/chinese-japanese-and-korean/use-kinsoku-settings.html"
  - title: "Customize Mojikumi spacing sets"
    url: "https://helpx.adobe.com/indesign/desktop/language-and-proofing/chinese-japanese-and-korean/customize-mojikumi-spacing-sets.html"
  - title: "Apply Tate‑chu‑yoko in vertical text"
    url: "https://helpx.adobe.com/indesign/desktop/language-and-proofing/chinese-japanese-and-korean/apply-tate-chu-yoko-in-vertical-text.html"
  - title: "Format CJK text"
    url: "https://helpx.adobe.com/indesign/desktop/language-and-proofing/chinese-japanese-and-korean/format-cjk-text.html"
---

# Kinsoku, Mojikumi and vertical composition

CJK editions expose additional controls for line breaks and spacing. Kinsoku limits breaks, while Mojikumi governs spacing between character classes.

1. **Breaks.** In `Type > Paragraph` choose a **Kinsoku** set for the language. Use `Type > Kinsoku Settings` to derive a set and add closing marks to the prohibited line-start list or opening marks to the line-end list.

2. **Adjustment.** In the Paragraph panel menu, choose **Kinsoku Break Type**. **Push in First** tries to fit the prohibited character on the current line. **Push out First** shifts text to the next line first.

![Kinsoku · Closing mark stays with preceding type · Tate-chu-yoko · Two digits share a vertical cell](./assets/cjk-composition.svg)

3. **Mojikumi.** Open `Type > Mojikumi Settings` and copy a base set. Adjust minimum, desired and maximum spacing by pair, such as punctuation beside ideographs. Select the new set in Paragraph.

4. **Vertical text.** Draw with the Vertical Type tool. Select a short digit run and choose **Tate-chu-yoko** in the Character panel menu. Its X and Y offsets center the horizontal run within the vertical line.
