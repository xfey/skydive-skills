---
name: obsidian-embeds
title: "Note transclusion, image dimensions and PDF embeds"
description: "Render a live section or block, scale an image and position an embedded PDF viewer."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Attachments", "PDF", "Copy link to selection"]
sources:
  - title: "Obsidian Help · Embed files"
    url: "https://help.obsidian.md/embeds"
  - title: "Obsidian Help · PDFs"
    url: "https://help.obsidian.md/pdf"
  - title: "Obsidian Help · Internal links"
    url: "https://help.obsidian.md/links"
---

# Note transclusion, image dimensions and PDF embeds

Prefix an internal link with `!` to display its target inline. Removing the prefix restores navigation.

1. Type `![[` and choose a file. `![[Note]]` follows the whole note, `![[Note#Heading]]` includes a section and `![[Note#^id]]` isolates a block. Edits at the source flow through.

2. Use `![[image.png|320]]` for proportional width in pixels or `![[image.png|320x180]]` to set both dimensions.

![Embed targets and sizing parameters](./assets/embeds.svg)

3. Use `![[file.pdf#page=3&height=400]]` for page 3 in a 400-pixel viewer. Join parameters with `&` after one `#`.

4. For a passage, select text in the PDF and right-click **Copy link to selection**. This creates a `selection=` link. Help documents page and height for embeds. Rectangular crops using `rect=` require an extension such as PDF++.
