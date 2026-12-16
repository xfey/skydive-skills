---
name: notion-button-blocks
title: "Page buttons, block placement and action order"
description: "A page button runs a reusable sequence at its location. A database button runs in the context of a row."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Button", "Show confirmation", "Insert blocks"]
sources:
  - title: "Buttons"
    url: "https://www.notion.com/help/buttons"
  - title: "Database buttons"
    url: "https://www.notion.com/help/database-buttons"
---

# Page buttons, block placement and action order

A page button runs a reusable sequence at its location. A database button runs in the context of a row.

1. Type `/` and choose `Button`. Name it and click `New action`. Use the gear on an existing button to reopen its steps.

2. Place `Show confirmation` before edits to let the user cancel before the sequence changes anything.

3. Choose `Insert blocks`, prepare the blocks and pick `Above button`, `Below button`, `At top of page` or `At bottom of page`.

![Button — Click · Show confirmation — Continue or cancel · Insert blocks — Above or below](./assets/diagram.svg)

4. Use `Add another step → Add page to` to create a database page. With `Open page or URL` select the page created by that step to open each new result.

5. Reorder steps with `⋮⋮`, keeping references after their producing actions. Select `Done`. Repeated clicks insert fresh copies.
