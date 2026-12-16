---
name: pixelmator-pro-font-features
title: "OpenType features, font variants and replacement"
description: "Inspect available glyph variants, variable faces and color glyphs before replacing a font across a document."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["OpenType", "variable fonts", "SVG fonts", "ligatures"]
sources:
  - title: "Modify fonts in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-au/guide/pixelmator-pro/pix53569f10f/mac"
  - title: "Format text characters in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-za/guide/pixelmator-pro/pix2919203b3/mac"
  - title: "Format characters"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/use-the-type-tool/format-characters"
---

# OpenType features, font variants and replacement

1. Press `T`, select a text layer or range and choose a font in Type. Open `Format > Font > Show Fonts` to access the macOS Fonts window.

2. In the Fonts window choose `More > Typography`. Available OpenType features depend on the selected face and characters.

3. Toggle supported ligatures, alternate glyphs or old-style figures. A ligature can join two letters into one glyph. Adjust spacing after choosing the glyph forms.

![Separate glyphs / Ligature / Weight variants](./assets/diagram.svg)

4. For a variable font inspect the faces exposed by the font picker. Try named weight or width variations. Check line wraps after changing width, especially in bounded boxes.

5. An OpenType-SVG font stores artwork inside glyphs. Select it as a font and inspect color rendering in the target export. If colors fall back, place separate SVG artwork for a fixed appearance.

6. Use `Format > Font > Replace Fonts` for document-wide substitution. Choose each replacement on the right and click Replace Fonts. Installing a missing font later does not undo the substitution.
