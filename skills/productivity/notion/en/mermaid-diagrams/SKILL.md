---
name: notion-mermaid-diagrams
title: "Mermaid diagrams in code blocks"
description: "The code block’s language determines whether Mermaid source can render as a diagram."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Mermaid", "Code block", "Flowchart"]
sources:
  - title: "Code blocks"
    url: "https://www.notion.com/help/code-blocks"
  - title: "Notion releases · 2021-12-23 · Mermaid code blocks"
    url: "https://www.notion.com/releases/2021-12-23"
  - title: "Notion releases · 2022-08-11 · Progress bars, default templates and /mermaid"
    url: "https://www.notion.com/releases/2022-08-11"
---

# Mermaid diagrams in code blocks

The code block’s language determines whether Mermaid source can render as a diagram.

1. Type `/mermaid` or insert `/code` and choose `Mermaid` in the top-left language menu. Enter diagram text without Markdown fences.

2. Start with `flowchart LR` for left-to-right layout or `flowchart TD` for top-down. Put `A[Input] --> B{Test}` on the next line.

3. Add `B -->|yes| C[Output]` on its own line. Reuse `B` in `B -->|no| A` to route a second edge back to the first node.

![Mermaid — flowchart LR · A --> B — Directed edge · B --> C & D — Two branches](./assets/diagram.svg)

4. In the second dropdown at the top left choose `Split` for code and diagram together or `Preview` for the rendered diagram alone.

5. `Wrap code` changes the source display. Use explicit newlines or Mermaid separators to end statements. `Copy` copies the source.
