---
name: zotero-colored-tags
title: "Colored tags, number keys and bulk cleanup"
description: "Map positions 1–9 to tags, filter by intersection and split, merge or remove library-wide labels."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Assign Color", "Split Tags", "Rename Tag"]
sources:
  - title: "Zotero · Collections and Tags"
    url: "https://www.zotero.org/support/collections_and_tags"
  - title: "Zotero 8 · en-US · zotero.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.dtd"
---

# Colored tags, number keys and bulk cleanup

In **Tags** in the item pane click **+**, enter a label and press `Return` (`Enter`). To tag many items, drag the selected rows onto a tag at lower left.

1. Right-click a tag in the selector and choose **Assign Color…**. Choose **Color** and **Position**, then **Set Color**. Up to nine positions are available per library.

2. With focus in the item list, press `1`–`9` to toggle that position’s tag on the selection. **Remove Color** releases the shortcut and preserves the tag.

![Position 1 → Key 1 toggles · Two selected tags → A ∩ B · Rename A to B → One shared tag](./assets/colored-tags.svg)

3. Click multiple tags to require them all. Click again to clear one filter. Turning off **Show Automatic** hides imported keywords from the selector.

4. In the selector, **Rename Tag…** affects every use in this library. Rename to an existing name to merge. **Split…** separates a compound tag by a delimiter. Check the pieces before applying. **Delete Tag…** removes it everywhere in this library.
