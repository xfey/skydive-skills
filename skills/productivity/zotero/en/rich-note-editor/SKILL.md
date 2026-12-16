---
name: zotero-rich-note-editor
title: "Rich notes, LaTeX, code blocks and citations"
description: "Use typed shortcuts for structure and math, insert citable records and search within one note."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Format Text", "Math Block", "Insert Citation", "LaTeX"]
sources:
  - title: "Zotero · Notes"
    url: "https://www.zotero.org/support/notes"
  - title: "Zotero 8 · en-US · note-editor.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/note-editor.ftl"
  - title: "Zotero note editor · Input rules"
    url: "https://github.com/zotero/note-editor/blob/master/src/core/input-rules.js"
---

# Rich notes, LaTeX, code blocks and citations

Open a note and choose **Format Text > Heading 2** or start a paragraph with `##` and a space. Use `>` and a space for **Block Quote**.

1. For inline math type `$x^2$` followed by a space. For a displayed equation type `$$` and a space on an empty line or choose **Math Block**, then enter LaTeX such as `\frac{a}{b}`.

2. Type three consecutive backticks at the start of an empty paragraph to create a code block. Surround a short inline fragment with one backtick on each side.

![## + Space → Heading 2 · $$ + Space → Math Block · Three backticks → Code block](./assets/rich-note-editor.svg)

3. Use **Insert Citation** to search for a record or drag a library item into the open editor. Dragging a reader annotation includes the passage and its source citation by default.

4. With focus inside the note, press `⌘F` (`Ctrl+F`) for **Find and Replace**. Use **Replace** for one match or **Replace All** to update the current note.
