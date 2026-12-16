---
name: libreoffice-calc-scenarios
title: "Scenarios and input snapshots"
description: "Store alternate values for the same cells and switch between them."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Scenarios", "Copy Back", "Navigator"]
sources:
  - title: "Using Scenarios"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/scenario.html"
  - title: "Create Scenario"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/06050000.html"
---

# Scenarios and input snapshots

Select only the cells whose values should vary. Hold `⌘` (`Ctrl`) for separate selections, then choose `Tools > Scenarios`.

1. Name the current values and add a comment. A visible border provides a selector for switching sets.

2. **Copy back** stores later edits in the active scenario. Leave it off to keep a baseline from absorbing trial values.

![Set A · Set B · Switch](./assets/calc-scenarios.svg)

3. Enter different values in the same cells and create another scenario. Dependent formulas remain in the sheet and recalculate on switching.

4. Use the border list or Navigator’s scenarios view to activate a set. Right-click its Navigator entry to edit properties or delete it.
