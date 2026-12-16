---
name: tableau-compute-using
title: "Compute Using, addressing and partition boundaries"
description: "Trace the sequence of marks and choose where a table calculation resets."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Specific Dimensions", "At the Level", "Restarting Every"]
sources:
  - title: "Tableau · Table Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations.htm"
  - title: "Tableau · Table Calculation Types"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations_definebasic_runningtotal.htm"
  - title: "Tableau · Customize Table Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations_custom.htm"
---

# Compute Using, addressing and partition boundaries

Addressing sets the traversal order. Partitioning creates independent groups, each with its own first mark.

1. On a measure choose **Add Table Calculation** or **Edit Table Calculation**. **Table (Across)** traverses each row, **Table (Down)** each column. **Pane** limits traversal to a subtable. **Cell** isolates a cell.

2. Under **Compute Using → Specific Dimensions**, check addressing dimensions. Unchecked dimensions partition the view. Drag checked fields to set outer-to-inner order.

![Table (Across) · Table (Down) · Pane (Across)](./assets/controls.svg)

3. With multiple addressing fields, **At the level** can insert positional breaks at an outer level. **Deepest** visits the innermost marks.

4. For a running sum addressing quarter then month, set **Restarting every** to quarter for a fresh sum each quarter. Leave year unchecked to partition by year.
