---
name: word-spacing-grid
title: "Line spacing, indents and document grid alignment"
description: "Resolve uneven line heights by separating paragraph spacing, line pitch and section grid constraints."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Line spacing", "Exactly", "Snap to grid", "Hanging indent"]
sources:
  - title: "Adjust indents and spacing | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/adjust-indents-and-spacing"
  - title: "Keyboard shortcuts in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/word/keyboard-shortcuts-in-word"
---

# Line spacing, indents and document grid alignment

**Indents and Spacing** sets the text block and baseline rhythm. A section’s document grid can override the apparent line step.

1. Open `Format > Paragraph` (Windows `Home > Paragraph` launcher). **Special > First line** shifts the opening line. **Hanging** shifts subsequent lines, also available with `⌘T` (`Ctrl+T`).

2. Use **Before/After** for paragraph gaps. **Don’t add space between paragraphs of the same style** suppresses those gaps between matching neighbors.

![Line height around a tall inline object](./assets/spacing-grid.svg)

3. **Multiple** scales the font’s single spacing. **At least** allows large glyphs and inline equations to raise the line. **Exactly** fixes a point value and may crop tall content.

4. With East Asian layout enabled, clear **Snap to grid when document grid is defined** for independent spacing. Windows `Layout > Page Setup > Document Grid` sets the section pitch. Mac availability depends on East Asian language support.
