---
name: notion-equations
title: "Inline and block equations with KaTeX"
description: "Use inline math inside prose or a separate block for a display equation."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["KaTeX", "Inline equation", "Block equation"]
sources:
  - title: "Math equations"
    url: "https://www.notion.com/help/math-equations"
---

# Inline and block equations with KaTeX

Use inline math inside prose or a separate block for a display equation.

1. Type `$$x^2$$` within a paragraph. The closing pair renders the expression in place.

2. Select existing notation and click `√x` or press `⌘⇧E` (`Ctrl+Shift+E`). In the inline input, press Enter to finish.

3. Use `/math` then Enter for a standalone block. Click inside or press `⌘Enter` (`Ctrl+Enter`) on the selected block to edit.

![$$x^2$$ — Inline · /math — Block equation · \frac{a}{b} — Grouped arguments](./assets/diagram.svg)

4. Use braces for multi-character indices and powers, as in `x_{ij}^{12}`. Enter `\frac{a}{b}` directly in the editor without dollar delimiters.

5. Click a rendered inline expression to reopen its source. For multiline alignment use `aligned` inside the expression. KaTeX supports a subset of LaTeX.
