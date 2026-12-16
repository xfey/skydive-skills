---
name: sketchup-layout-scrapbooks
title: "LayOut scrapbooks and shared Auto-Text"
description: "Reuse detail symbols and keep sheet identifiers current on shared layers."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["LayOut", "Scrapbooks", "Auto-Text", "Shared Layers"]
sources:
  - title: "LayOut · Working with Scrapbooks of Reusable Entities"
    url: "https://help.sketchup.com/en/layout/working-scrapbooks-reusable-entities"
  - title: "LayOut · Automating Title Block Text with Auto-Text Tags"
    url: "https://help.sketchup.com/en/layout/automate-titleblocks"
  - title: "LayOut · Using Layers"
    url: "https://help.sketchup.com/en/layout/using-layers"
---

# LayOut scrapbooks and shared Auto-Text

In LayOut open **Window → Scrapbooks**. Choose a collection and page, then drag an entity onto the sheet. To stamp several copies, click the source once and click each destination.

- For custom symbols group related strokes and text in a LayOut document. Choose **File → Save As Scrapbook**, name it and pick a Scrapbook Folder. Each document page becomes a scrapbook page.

- **Scrapbooks → Edit** opens the source document. Save changes there for future insertions. Items already placed on sheets are editable copies.

![Scrapbook  ·  placed copies · Shared field  ·  page numbers](./assets/controls.svg)

- For a repeated title block use **Layers → Add New Layer** and click the single-page icon to switch it to the four-page shared icon. Place the frame once on that layer.

- Inside a text box choose **Text → Insert Auto-Text** or type `<PageNumber>` and `<PageName>`. A shared field resolves separately for the page being displayed.

- **Text → Customize Auto-Text** opens document settings for company, date formatting and custom values. Lock the shared layer after positioning to keep its frame out of regular selections.
