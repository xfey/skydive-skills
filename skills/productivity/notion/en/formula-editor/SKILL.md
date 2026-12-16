---
name: notion-formula-editor
title: "Formula editor, property tokens and local variables"
description: "Formulas 2.0 evaluates one expression per row and preserves numbers, dates, lists and page references."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Formulas 2.0", "let()", "lets()"]
sources:
  - title: "Intro to formulas"
    url: "https://www.notion.com/help/formulas"
  - title: "Formula syntax & functions"
    url: "https://www.notion.com/help/formula-syntax"
  - title: "Formulas 2.0: How to use Notion’s new and improved formulas with your existing setups"
    url: "https://www.notion.com/help/guides/new-formulas-whats-changed"
---

# Formula editor, property tokens and local variables

Formulas 2.0 evaluates one expression per row and preserves numbers, dates, lists and page references.

1. Open the slider menu → `Edit properties → New property → Formula → Edit formula`. Open from a row for a live preview using that record.

2. Choose a property from the editor or enter `prop("N")` for a number column named N. The editor displays the reference as a token.

3. Read the argument hints or toggle `Show types` to distinguish a list from a single value. Use `format()` only when the result should be text.

![prop("N") — N = 4 · let(x, …) — x = 4 · x * 2 — 8](./assets/diagram.svg)

4. `let(x, prop("N"), x * 2)` binds x for the final expression. The variable exists only inside this formula.

5. `lets(x, prop("N"), y, x * 2, x + y)` binds in order. With N = 4, y is 8 and the last expression returns 12.
