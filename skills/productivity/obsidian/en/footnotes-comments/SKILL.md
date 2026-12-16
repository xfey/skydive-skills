---
name: obsidian-footnotes-comments
title: "Footnote references, inline notes and comments"
description: "Place numbered references, inspect definitions in a sidebar and hide editorial comments in Reading view."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Insert footnote", "Footnotes view", "Toggle comment"]
sources:
  - title: "Obsidian Help · Basic formatting syntax"
    url: "https://help.obsidian.md/syntax"
  - title: "Obsidian Help · Footnotes view"
    url: "https://help.obsidian.md/plugins/footnotes"
---

# Footnote references, inline notes and comments

Footnotes produce visible references. Text enclosed in double percent signs stays in the editable source.

1. Use `⌘P` (`Ctrl+P`) and **Insert footnote**. For a named reference put `[^id]` in the sentence and `[^id]: Text` on its own line.

2. The identifier connects both ends. Reading view numbers references by appearance. For a short inline footnote use `^[Text]` with the caret outside the brackets.

![How annotation syntax renders](./assets/footnotes-comments.svg)

3. Inline footnotes render in Reading view only. On versions offering **Footnotes view**, enable it in `Settings > Core plugins` and run **Show footnotes** to list the current note’s footnotes.

4. Select text and run **Toggle comment** or wrap it in `%%` on both sides. Comments can span lines and remain visible in Editing view.
