---
name: word-watermark-page-borders
title: "Watermark placement and section page borders"
description: "Isolate a header-anchored watermark and set border scope and offsets for a section."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Watermark", "Page Borders", "Measure from", "Header"]
sources:
  - title: "Insert a watermark | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/training/insert-a-watermark"
  - title: "Add a border to a page | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/training/add-a-border-to-a-page"
---

# Watermark placement and section page borders

A **watermark** is normally a floating object in the header. A **page border** uses section settings and has its own scope.

1. Use `Design > Watermark`. Choose **Text** or **Picture** (Windows **Custom Watermark**), then select diagonal or horizontal text, or adjust image scale and **Washout**.

2. To keep it in one section, separate that section with section breaks. Open the header and detach **Link to Previous** there and in the following section before deleting unwanted copies.

![Header objects and page boundaries](./assets/watermark-page-borders.svg)

3. Double-click the header to select and reposition the watermark by its handles. First, odd and even headers may each contain a copy.

4. Choose `Design > Page Borders > Page Border`. Set **Apply to** to this section or first page only. In **Options** measure from **Text** or **Edge of page** and increase the inset if the printer clips the rule.
