---
name: obsidian-note-composer
title: "Note composer extraction and file merging"
description: "Move a selection or a whole note, control insertion position and configure source links and templates."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Note composer", "Extract current selection...", "Merge current file with another file...", "Text after extraction"]
sources:
  - title: "Obsidian Help · Note composer"
    url: "https://help.obsidian.md/plugins/note-composer"
  - title: "Obsidian Help · Internal links"
    url: "https://help.obsidian.md/links"
---

# Note composer extraction and file merging

Extraction keeps the source note. Merging moves the whole source into the destination and redirects links to it.

1. Enable `Settings > Core plugins > Note composer`. In Editing view select text and right-click **Extract current selection...**. Type a new name and press `⌘Enter` (`Ctrl+Enter`) to extract into a new note.

2. For the entire active note press `⌘P` (`Ctrl+P`), run **Merge current file with another file...** and choose a destination. Confirm **Merge** to remove the source after combining.

![Destination order and source retention](./assets/note-composer.svg)

3. For either operation, `Enter` appends to an existing destination and `Shift+Enter` prepends. Under `Settings > Note composer > Text after extraction` choose **Link to new file**, **Embed new file** or **None**.

4. Set **Template file location** for a new destination. `{{fromTitle}}` and `{{newTitle}}` name the two notes. `{{content}}` positions the moved text. Omitting it appends the text after the template.
