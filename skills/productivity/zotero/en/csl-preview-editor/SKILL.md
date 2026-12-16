---
name: zotero-csl-preview-editor
title: "Compare Style Preview output and edit CSL safely"
description: "Preview selected records across styles and give a customized CSL file its own persistent identity."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Style Preview", "Style Editor", "CSL", "Locator"]
sources:
  - title: "Zotero · Zotero Style Preview"
    url: "https://www.zotero.org/support/dev/citation_styles/preview_pane"
  - title: "Zotero · Editing CSL Styles - Step-by-Step Guide"
    url: "https://www.zotero.org/support/dev/citation_styles/style_editing_step-by-step"
  - title: "Zotero 8 · en-US · preferences.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/preferences.dtd"
---

# Compare Style Preview output and edit CSL safely

Select representative records in the library, then open **Settings > Cite > Style Preview**. Include several item types and repeated authors to expose formatting differences.

1. Compare the citation and bibliography for the same selection. Filter by style class or adjust the language to isolate differences in dates, labels and punctuation.

2. Use **Settings > Cite > Style Editor** to inspect a single CSL source. Choose a style and test a page locator. Edit the independent parent if a dependent style contains only a link.

![Selected records → Style Preview · One CSL file → Style Editor · New title + ID → Separate style](./assets/csl-preview-editor.svg)

3. Change the copy’s `<title>` and `<id>` under `<info>` so upstream updates cannot replace it. Keep any self link consistent. Modify the relevant macro, citation or bibliography block.

4. Save a `.csl` file and install it in **Style Manager**. Select its distinct title in the document and refresh to apply the change.
