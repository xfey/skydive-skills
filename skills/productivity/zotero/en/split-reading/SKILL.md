---
name: zotero-split-reading
title: "Reader tabs, split panes and independent scrolling"
description: "Compare distant pages in one attachment and move a second document to its own window."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Split Vertically", "Split Horizontally", "Move to New Window"]
sources:
  - title: "Zotero · Zotero PDF Reader and Note Editor"
    url: "https://www.zotero.org/support/pdf_reader"
  - title: "Zotero 8 · en-US · zotero.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.dtd"
---

# Reader tabs, split panes and independent scrolling

Double-click an attachment to open a reader tab. To keep that behavior, leave **Settings > General > Open files in new windows instead of tabs** off.

1. For two positions in the same PDF use **View > Split Vertically** for side-by-side panes or **View > Split Horizontally** for one above the other.

2. Scroll within either half independently and drag the divider to redistribute space. Both panes refer to one attachment and share annotations.

![Tab A + Tab B → Two files · Vertical split → Page 3 │ Page 18 · Horizontal split → Top / bottom](./assets/split-reading.svg)

3. Toggle the active split command again to return to one pane. To compare distinct files, open each in a tab and right-click a tab for **Move to New Window**.

4. Use `⌘W` (`Ctrl+W`) to close the active reader tab. The parent item and attachment remain available in the library.
