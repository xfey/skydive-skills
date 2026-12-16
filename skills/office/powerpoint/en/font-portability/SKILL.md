---
name: powerpoint-font-portability
title: "Replace Fonts and embed editable type"
description: "Replace a typeface across slides and decide whether a saved file carries used characters or the full font."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Replace Fonts, Embed fonts, Save, Theme Fonts]
sources:
  - title: "Change the fonts in a presentation | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/change-the-fonts-in-a-presentation"
  - title: "Replace Fonts in PowerPoint 365 for Mac | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/textandfonts/365-mac/replace-fonts.html"
  - title: "Embed Fonts in PowerPoint 2016 for Mac | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/textandfonts/2016-mac/embed-fonts.html"
---

# Replace Fonts and embed editable type

On Mac open `Format > Replace Fonts` in the menu bar (Windows `Home > Replace > Replace Fonts`). Choose the old family under **Replace** and the new one under **With**.

1. Use a family with the required scripts. A Latin-only font cannot supply Chinese glyphs. For new placeholders also set the theme pair under `Design > Variants > Fonts`.

2. Open `PowerPoint > Settings > Save` (older Mac **Preferences**, Windows `File > Options > Save`). Select **Embed fonts in the file** for this presentation.

![Replace Fonts (A → B) · Used characters (Smaller file) · All characters (Editable)](./assets/font-portability.svg)

3. **Embed only the characters used** reduces size, especially for CJK text. New characters may fall back. **Embed all characters** supports subsequent edits if the font permits editable embedding.

4. Save as PPTX. If PowerPoint reports restricted embedding, replace that family or export a fixed-layout PDF. Replacing fonts can change line breaks even at the same point size.
