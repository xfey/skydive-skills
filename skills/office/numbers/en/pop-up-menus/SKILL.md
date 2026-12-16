---
name: numbers-pop-up-menus
title: "Pop-up menus from existing values"
description: "Build a deduplicated list, set a default and choose items without leaving the keyboard."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Pop-Up Menu", "Start with Blank", "Start with First Item"]
sources:
  - title: "Add controls to cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-checkboxes-and-other-controls-to-cells-tan2a2aa073d/mac"
  - title: "Format dates, currency, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/format-dates-currency-and-more-tan23393f3a/15.4/mac/1.0"
---

# Pop-up menus from existing values

Build a deduplicated list, set a default and choose items without leaving the keyboard.

1. Select up to 250 populated cells and choose `Format > Cell > Data Format > Pop-Up Menu`. Repeated values become one option. Each cell starts at its original value.

2. An empty selection starts with placeholders. Double-click an item to rename it, use **+** or **−** to add or remove entries and drag to change their order. The limit is 250 items.

3. Choose **Start with Blank** to leave unchosen cells empty. **Start with First Item** supplies the top item by default.

![Source → A · B · A → 3 cells · Menu → A · B → 2 items · Default → ∅ or A → Blank or first](./assets/diagram.svg)

4. Numbers recognizes numeric entries, dates and durations. Converted ratings become numbers, while checkboxes become the text “true” or “false”.

5. Select the cell, press Space, navigate with arrow keys and press Space again. To retain the selected label without a menu, change the format to **Text**.
