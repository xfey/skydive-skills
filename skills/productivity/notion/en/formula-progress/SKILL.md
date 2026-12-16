---
name: notion-formula-progress
title: "Clamped progress bars and styled status badges"
description: "Keep a numeric ratio for sorting and derive text for display in a second formula."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Formulas 2.0", "progress", "style()"]
sources:
  - title: "Intro to formulas"
    url: "https://www.notion.com/help/formulas"
  - title: "Formula syntax & functions"
    url: "https://www.notion.com/help/formula-syntax"
  - title: "Notion releases · 2022-08-11 · Progress bars, default templates and /mermaid"
    url: "https://www.notion.com/releases/2022-08-11"
---

# Clamped progress bars and styled status badges

Keep a numeric ratio for sorting and derive text for display in a second formula.

1. In `Edit formula` use number properties `Done` and `Total`. Name the formula `Ratio` and enter `if(prop("Total") > 0, min(1, max(0, prop("Done") / prop("Total"))), 0)`.

2. A nonpositive total returns zero. For a native bar or ring, open `Ratio → Edit property` and set the divisor to 1, since the ratio is limited to 0–1.

3. In another formula enter `let(n, floor(prop("Ratio") * 10), repeat("█", n) + repeat("░", 10 - n))` for ten whole segments.

![Ratio — 0.6 · 10 segments — 6 filled · style() — Active at 60%](./assets/diagram.svg)

4. For a badge use `ifs(prop("Ratio") >= 1, style("Done", "b", "green_background"), prop("Ratio") > 0, style("Active", "blue"), "Pending")`.

5. `ifs()` stops at the first true condition, so test completion first. `"b"` adds bold and `"_background"` switches from font to fill color.
