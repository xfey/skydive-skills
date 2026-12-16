---
name: zotero-collection-membership
title: "Collection membership and subcollection visibility"
description: "File one item in several places, move its membership and reveal every containing collection."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["New Subcollection", "Show Items from Subcollections", "Libraries and Collections"]
sources:
  - title: "Zotero · Collections and Tags"
    url: "https://www.zotero.org/support/collections_and_tags"
  - title: "Zotero · How can I see what collections my item is in?"
    url: "https://www.zotero.org/support/kb/collections_containing_an_item"
  - title: "Zotero 8 · en-US · standalone.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/standalone.dtd"
---

# Collection membership and subcollection visibility

Right-click **My Library** and select **New Collection…**. Then right-click a collection for **New Subcollection…**. Collections group records without moving their files into disk folders.

1. Drag items from A to B to keep both memberships. Hold `⌘` (`Shift`) during the drag to move from A to B. Edits are visible in both views of the same record.

2. **View > Show Items from Subcollections** includes descendants in the parent view without assigning their items directly to the parent.

![Drag A to B → A + B · ⌘ / Shift drag → B only · Library total → 1 record](./assets/collection-membership.svg)

3. Select a row and hold `⌥` (`Ctrl` on Windows and Linux in 7/8, formerly `Alt` on Linux) to highlight its collections. **Libraries and Collections** lists them in the item pane.

4. **Remove Item from Collection…** drops one membership. **Move to Trash** removes the record from the library’s active collections. Deleting a collection alone preserves its items.
