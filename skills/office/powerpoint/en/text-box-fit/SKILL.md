---
name: powerpoint-text-box-fit
title: "Text box AutoFit, internal margins and columns"
description: "Choose whether overflow changes text size, frame size or neither and calculate usable column width."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Format Shape, Text Box, AutoFit, Columns, Wrap text]
sources:
  - title: "Set text direction and position in a shape or text box in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/training/set-text-direction-and-position-in-a-shape-or-text-box-in-powerpoint"
  - title: "Text Box Autofit Options in PowerPoint 2016 for Mac | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/textandfonts/2016-mac/text-box-autofit-options.html"
  - title: "Change text alignment, indentation, and spacing in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/change-text-alignment-indentation-and-spacing-in-powerpoint"
---

# Text box AutoFit, internal margins and columns

Right-click a text box border > `Format Shape > Text Options > Text Box`. Enable **Wrap text in shape** for line breaks within the available width.

1. **Do not Autofit** preserves dimensions and type size even when text overflows. **Shrink text on overflow** reduces type size as the frame fills.

2. **Resize shape to fit text** grows the frame. With wrapping enabled, a horizontal text box typically grows vertically. Set **Vertical alignment** to anchor text at top, middle or bottom.

![No AutoFit (Overflow) · Shrink text (Fixed frame) · Two columns (Gap g)](./assets/text-box-fit.svg)

3. Enter four internal margins. These move text away from the frame. Paragraph indents move individual lines further inside that area.

4. Use **Columns** or `Home > Paragraph > Columns > More Columns`. For n columns and gap g, column width = (box width − left and right margins − (n−1)g) ÷ n. Text flows between columns.
