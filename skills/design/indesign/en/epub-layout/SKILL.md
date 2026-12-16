---
name: indesign-epub-layout
title: "Reflowable and fixed-layout EPUB export"
description: "Choose a reading model, define content order and split reflowable sections at heading styles."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["EPUB", "Reflowable", "Fixed Layout", "Articles", "Export Tagging"]
sources:
  - title: "Export to EPUB"
    url: "https://helpx.adobe.com/indesign/desktop/save-export-and-publish/export-to-epub/export-to-epub.html"
  - title: "EPUB export options in InDesign"
    url: "https://helpx.adobe.com/indesign/desktop/save-export-and-publish/export-to-epub/epub-export-options.html"
  - title: "Map styles to export tags"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/map-styles-to-export-tags.html"
  - title: "Create and manage articles"
    url: "https://helpx.adobe.com/indesign/desktop/save-export-and-publish/export-to-html-and-web/create-and-manage-articles.html"
---

# Reflowable and fixed-layout EPUB export

Reflowable EPUB repaginates for reader settings. Fixed Layout preserves designed page coordinates and scales the page as a unit.

1. **Format.** Choose `File > Export` with `⌘E` (`Ctrl+E`). Select EPUB (Reflowable) for resizable text or EPUB (Fixed Layout) for spatially dependent content. Fixed Layout uses EPUB 3.

2. **Order.** For reflowable content organize included items in `Window > Articles`. In export choose Same as Articles Panel instead of relying on page positions. Anchor figures in the story to keep them beside related text.

![Reflowable · New line breaks in narrower views · Fixed Layout · Same page geometry at a smaller scale](./assets/epub-layout.svg)

3. **Structure.** Map paragraph styles to `h1`, `h2` or `p` under Export Tagging > EPUB and HTML. Enable Split Document on major headings and choose Based on Paragraph Style Export Tags during export. Use Multi Level (TOC Style) for navigation.

4. **Fixed pages.** Use Spread Control to retain paired pages or convert each spread to a landscape page. Set image alt text in Object Export Options and inspect the exported EPUB at different viewport sizes.
