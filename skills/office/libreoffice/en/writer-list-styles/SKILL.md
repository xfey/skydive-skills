---
name: libreoffice-writer-list-styles
title: "List styles and numbering restarts"
description: "Control nested markers independently of heading numbers."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "List Styles", "Numbering", "Indent"]
sources:
  - title: "Numbering and Paragraph Styles"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/using_numbering.html"
  - title: "Modifying Numbering in an Ordered List"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/numbering_paras.html"
---

# List styles and numbering restarts

Open `View > Styles > List Styles` and double-click a style with the list paragraphs selected.

1. Edit the list style to set the marker or number format per level. Its position settings separate marker alignment from the text indent.

2. At the start of an item press `Tab` to descend one level and `Shift+Tab` to return to its parent level.

![Level 1 · Tab · Restart](./assets/writer-list-styles.svg)

3. To reuse the same numbering whenever a paragraph style is applied, assign the list style in that paragraph style’s outline and list settings.

4. Use the item’s context menu to restart or resume numbering after intervening text. Use `Tools > Heading Numbering` for chapter hierarchies.
