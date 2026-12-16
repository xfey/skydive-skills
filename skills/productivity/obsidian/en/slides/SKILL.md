---
name: obsidian-slides
title: "Slide separators and presentation controls"
description: "Turn Markdown sections into a presentation while keeping YAML boundaries distinct from slide breaks."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Slides", "Start presentation", "Markdown"]
sources:
  - title: "Obsidian Help · Slides"
    url: "https://help.obsidian.md/plugins/slides"
  - title: "Obsidian Help · Basic formatting syntax"
    url: "https://help.obsidian.md/syntax"
  - title: "Obsidian Help · Properties"
    url: "https://help.obsidian.md/properties"
---

# Slide separators and presentation controls

**Slides** presents a note in document order. A horizontal rule marks each slide boundary.

1. Enable `Settings > Core plugins > Slides`. In Editing view place `---` on a line by itself between slides, with a blank line on each side.

2. Start the first slide after any opening YAML properties block. A heading changes text hierarchy. Insert a separate rule wherever the presentation should advance.

![A Markdown rule separates two presentation pages](./assets/slides.svg)

3. Right-click the note tab and select **Start presentation** or run it from `⌘P` (`Ctrl+P`). Markdown formatting and embeds remain in the source note.

4. Use `←` and `→` or the arrows at lower right. `Space` advances one page. `Esc` or the upper-right × exits to the note.
