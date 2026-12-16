---
name: pages-find-replace
title: "Find and Replace with invisible characters"
description: "Scope word matches and distinguish paragraph, line, tab, page and column breaks."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Find & Replace", "Whole Words", "Match Case", "Invisibles"]
sources:
  - title: "Find and replace text in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/find-and-replace-text-tan72486d0d/14.4/mac/1.0"
  - title: "View formatting symbols and layout guides in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/view-formatting-symbols-and-layout-guides-tan322bf978a/13.2/mac/1.0"
  - title: "Keyboard shortcuts for Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/keyboard-shortcuts-tanc0ffef022/16.0/mac/1.0"
---

# Find and Replace with invisible characters

Scope word matches and distinguish paragraph, line, tab, page and column breaks.

1. Press ⌘F or choose `View > Show Find & Replace`. ⌘E puts selected text in the search field. Use the left pop-up menu to switch to **Find & Replace**.

2. Combine **Whole Words** and **Match Case** to restrict matches. Search includes headers, comments, boxes, notes and tables. ⌘G advances and ⇧⌘G goes back.

3. In versions supporting formatting searches, type `\n` for a paragraph break, `\i` for a soft line break, `\t` for a tab, `\p` for a page break or `\c` for a column break. ⇧⌘I exposes the marks in context.

![Paragraph — Return · Line break — Shift + Return · Tab — Next stop · Page and column — Forced breaks](./assets/diagram.svg)

4. **Replace** changes the active match. **Replace & Find** advances after changing it. With an empty lower field, **Replace All** deletes all editable matches.

5. Formula cells cannot be replaced this way. Replacing a displayed fraction in an ordinary numeric cell also changes its underlying value. Press Esc to close Find.
