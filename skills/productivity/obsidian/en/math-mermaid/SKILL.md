---
name: obsidian-math-mermaid
title: "MathJax equations and Mermaid diagrams"
description: "Render inline and display math, set diagram direction and turn Mermaid nodes into internal links."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["MathJax", "LaTeX", "Mermaid", "Insert math block"]
sources:
  - title: "Obsidian Help · Advanced formatting syntax"
    url: "https://help.obsidian.md/advanced-syntax"
  - title: "Obsidian Help · Basic formatting syntax"
    url: "https://help.obsidian.md/syntax"
---

# MathJax equations and Mermaid diagrams

MathJax interprets LaTeX-style math between dollar signs. Mermaid reads a fenced block labeled `mermaid`.

1. Write `$x_i^2$` inline. For a centered formula run **Insert math block** via `⌘P` (`Ctrl+P`) or put `$$` on lines above and below `\frac{a}{b}`.

2. Use **Insert code block**. Add `mermaid` immediately after the opening three backticks. Put `flowchart LR` on the next line and `A --> B` below it, before the closing fence.

![Delimiters and flow direction](./assets/math-mermaid.svg)

3. Change `LR` to `TD` for top-down flow. Give a node a label with `A[Note]` and add `class A internal-link` to open the note named by that label.

4. Move the caret outside the block in Live Preview or press `⌘E` (`Ctrl+E`) for Reading view. Return to Source mode to edit delimiters.
