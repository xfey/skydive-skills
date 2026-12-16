---
name: macos-shortcuts-repeat-results
title: "Repeat counts, Repeat Item and collected results"
description: "Track an item and its index independently and return one result per iteration."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Repeat", "Repeat with Each", "Repeat Item", "Repeat Index", "Repeat Results"]
sources:
  - title: "Use Repeat actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-repeat-actions-apdc11deb2c1/7.0/mac/26"
  - title: "Use list actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-list-actions-apd4dcacc115/7.0/mac/26"
---

# Repeat counts, Repeat Item and collected results

Track an item and its index independently and return one result per iteration.

1. Add **Repeat** for a fixed count. Control-click its count and select a number variable or **Ask Each Time** for a dynamic limit.

2. For a list, use **Repeat with Each** and choose the list token. Drag the loop body inside the indented region above **End Repeat**.

3. Inside the block, **Repeat Item** is the current object. **Repeat Index** starts at 1 in either kind of loop.

![Repeat with Each — A    B    C → Repeat Index — 1    2    3 → Repeat Results — 1A   2B   3C](./assets/diagram.svg)

4. For nested loops choose the numbered inner variable, such as **Repeat Index 2**, when referring to the inner counter.

5. End each pass with the desired value. **Repeat Results** collects those outputs in order. Put **Quick Look** after the end marker to inspect the list once.
