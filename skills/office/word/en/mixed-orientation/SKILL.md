---
name: word-mixed-orientation
title: "Mixed portrait and landscape sections"
description: "Rotate one page range while controlling header links and the page sequence on both boundaries."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Orientation", "Landscape", "This section", "Page Setup"]
sources:
  - title: "Change page orientation to landscape or portrait | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/change-page-orientation-to-landscape-or-portrait"
  - title: "Use section breaks to change the layout or formatting in one section of your Word document | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/use-section-breaks-to-change-the-layout-or-formatting-in-one-section-of-your-word-document"
  - title: "Link to previous | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/link-to-previous"
---

# Mixed portrait and landscape sections

Page **Orientation** belongs to a section. A landscape insert between portrait pages needs boundaries on both sides.

1. Place `Layout > Breaks > Next Page` section breaks immediately before and after the range. Turn on ¶ to distinguish them from ordinary page breaks.

2. Click in the middle section and choose `Layout > Orientation > Landscape`. In the page settings dialog use **Apply to > This section**. On Mac the equivalent scope is under `Format > Document`.

![Next Page breaks isolate the wide page](./assets/mixed-orientation.svg)

3. Alternatively select complete paragraphs and choose **Selected text** with landscape in page setup. Word creates the section boundaries. Avoid adding a second pair manually.

4. Before changing a wide header, turn off **Link to Previous** in sections 3 and 2 for that header. Keep **Format Page Numbers > Continue from previous section** in both for uninterrupted folios.
