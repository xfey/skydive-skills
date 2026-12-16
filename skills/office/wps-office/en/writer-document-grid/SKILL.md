---
name: wps-office-writer-document-grid
title: "Document grid and East Asian spacing"
description: "Set lines per page independently of character pitch and script spacing."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "No Grid", "Line Grid", "Character Grid"]
sources:
  - title: "WPS Docs Grid Feature User Guide"
    url: "https://help.wps.com/c/wps-docs-page-layout/2104742043246514178-wps-docs-grid-feature-user-guide"
  - title: "Guide to Line Break and Pagination Features in WPS Docs"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104742023101272065-guide-to-line-break-and-pagination-features-in-wps-docs"
  - title: "WPS Docs Asian Layout Feature User Guide"
    url: "https://help.wps.com/c/wps-docs-page-layout/2104742038964129794-wps-docs-asian-layout-feature-user-guide"
---

# Document grid and East Asian spacing

In Writer click the launcher in `Page > Page Setup > Document Grid`. Set paper size, margins and writing direction before the grid.

1. Choose **Specify Line Grid Only** to fix vertical pitch while leaving glyphs proportional. **No Grid** releases both constraints.

2. Choose **Specify Line and Character Grid** to set both counts. A 28 × 22 grid has 616 positions before indents, headings and paragraph ends.

![No Grid · Line Grid · Character Grid](./assets/writer-document-grid.svg)

3. Scope the change to the whole document or selected text. Snapping a paragraph to the grid can override a smaller line spacing.

4. For mixed scripts inspect `Home > Paragraph > Line and Page Breaks` for automatic spacing between Chinese, Latin letters and digits.
