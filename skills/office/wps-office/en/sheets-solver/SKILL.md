---
name: wps-office-sheets-solver
title: "Solver objectives, constraints and methods"
description: "Optimize a formula over multiple variable cells with explicit bounds."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Solver", "Variables", "Constraint", "Objective"]
sources:
  - title: "WPS Sheets Solver Usage Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2120362915226533889-wps-sheets-solver-usage-guide-for-mac"
  - title: "WPS Sheets Solver Usage Guide"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2104459974775787521-wps-sheets-solver-usage-guide"
---

# Solver objectives, constraints and methods

Open `Data > What-If Analysis > Solver` in Spreadsheets. Select the formula in **Set Objective** on Mac (**Set Target** on Windows).

1. Choose **Max**, **Min** or **Value Of**. A fixed target asks for feasibility at a number, while the first two seek an extreme.

2. Set **By Changing Variable Cells** to editable inputs such as B2:B5. The target must depend on them through formulas.

![Variables · Constraint · Objective](./assets/sheets-solver.svg)

3. Use **Add** to pair a cell or range with a comparison and bound, for example B2:B5 ≥ 0 and a total in B6 ≤ 100.

4. Choose **Simplex LP** for linear models or **GRG Nonlinear** for smooth nonlinear relationships where offered. Click **Solve** and inspect the returned constraints before retaining values.
