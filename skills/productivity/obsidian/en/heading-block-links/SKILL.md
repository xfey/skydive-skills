---
name: obsidian-heading-block-links
title: "Heading paths, block IDs and page previews"
description: "Target nested sections or a single paragraph, search vault-wide suggestions and preview a destination in place."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Rename this heading...", "Rename this block ID...", "Page preview"]
sources:
  - title: "Obsidian Help · Internal links"
    url: "https://help.obsidian.md/links"
  - title: "Obsidian Help · Page preview"
    url: "https://help.obsidian.md/plugins/page-preview"
---

# Heading paths, block IDs and page previews

A heading path follows document structure. A block ID identifies one unit even without a heading.

1. Type `[[Note#` and choose a heading. Chain levels as `[[Note#A#B]]` or omit the filename for `[[#A]]`. Start with `[[##` to search headings throughout the vault.

2. Use `[[Note#^` to pick a block and generate an ID. Start with `[[^^` for vault-wide block suggestions. Append `|Label` before the closing brackets for shorter text.

![Targets within one note](./assets/heading-block-links.svg)

3. For manual IDs add a space and `^id-1` after a paragraph or list item. To address an entire list, table or quote, put the ID on its own line with blank lines on both sides. Use letters A–Z, a–z, digits and hyphens.

4. Enable `Settings > Core plugins > Page preview`. In Editing view hold `⌘` (`Ctrl`) while hovering over the link to inspect its target without leaving the note.
