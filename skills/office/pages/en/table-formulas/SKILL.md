---
name: pages-table-formulas
title: "Formula Editor and preserved cell references"
description: "Build range expressions and keep either dimension stable when copying a formula."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Formula Editor", "SUM", "Preserve Row", "Preserve Column"]
sources:
  - title: "Calculate values using data in table cells in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/calculate-values-using-data-in-table-cells-tana41710df7/16.0/mac/1.0"
  - title: "Keyboard shortcuts for Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/keyboard-shortcuts-tanc0ffef022/16.0/mac/1.0"
---

# Formula Editor and preserved cell references

Build range expressions and keep either dimension stable when copying a formula.

1. Click a result cell and type `=` to open the Formula Editor. Double-click a cell containing an existing formula to edit its expression instead of overwriting it.

2. Type `=SUM(B2:B6)` or select a function in the Functions Browser and drag over the argument range. Click cell addresses to replace references without retyping the whole expression.

3. Click the reference token’s triangle and choose **Preserve Row** or **Preserve Column**. The dollar sign marks a fixed coordinate. Both options together fix the entire address.

![Relative — Move one each · Preserve Column — Column stays B · Preserve both — Fixed address](./assets/diagram.svg)

4. With a reference selected inside the editor, ⌘K and ⇧⌘K cycle forward and backward through reference modes. Range endpoints can have different preservation settings.

5. Return or Tab commits, Esc discards. Click a syntax error icon to read its message. When another cell is responsible, click the address in the message to inspect that input.
