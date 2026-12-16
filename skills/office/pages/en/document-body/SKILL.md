---
name: pages-document-body
title: "Document Body and layout conversion"
description: "Identify the page model and preserve inline content when switching to a canvas."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Document Body", "Word Processing", "Page Layout", "Convert to Page"]
sources:
  - title: "Intro to word-processing and page layout documents in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/word-processing-or-page-layout-tan6129a1862/16.0/mac/1.0"
  - title: "Use templates in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/use-templates-tan5c52a733c/16.0/mac/1.0"
  - title: "Rearrange pages or sections in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/rearrange-pages-or-sections-tanfec22c609/15.4/mac/1.0"
---

# Document Body and layout conversion

Identify the page model and preserve inline content when switching to a canvas.

1. Open the **Document** sidebar. With **Document Body** selected, typing into the body creates pages as text overflows. Without it, add pages manually and put text in boxes or shapes.

2. In `View > Page Thumbnails`, dragging a word-processing thumbnail moves its entire section. In page layout, drag an individual page to reorder it.

3. Before using `File > Convert to Page` or clearing **Document Body**, copy the body and inline objects. Conversion deletes both. Objects set to **Stay on Page** survive.

![Word processing — Automatic pages · Conversion — Body + inline objects · Page layout — Paste into a box](./assets/diagram.svg)

4. Confirm conversion, click **Text** in the toolbar, enter the new box and paste. Add or link boxes if the pasted text overflows.

5. To return, choose `File > Convert to Word Processing` or select **Document Body**. Existing boxes remain separate objects. Cut their text into the body for automatic pagination and adjust wrapping around retained objects.
