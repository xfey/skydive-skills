---
name: excel-solver-production-mix
title: "Solver linear optimization with integer constraints"
description: "Connect a SUMPRODUCT objective to variable cells and configure Simplex LP bounds and integer constraints."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Solver, Simplex LP, SUMPRODUCT, integer constraints]
sources:
  - title: "Define and solve a problem by using Solver | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/define-and-solve-a-problem-by-using-solver"
  - title: "Load the Solver Add-in in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/load-the-solver-add-in-in-excel"
  - title: "Solver in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/data-analysis/solver.html"
---

# Solver linear optimization with integer constraints

Use **Simplex LP** when both the objective and constraints are linear. Put variables A and B in B2:C2, initially zero. Enter objective coefficients (30,20) in row 3 and constraint coefficients (2,1) and (1,2) in rows 4 and 5.

1. Enable **Solver Add-in** in `Tools > Excel Add-ins` on Mac. On Windows use `File > Options > Add-ins`, select **Excel Add-ins** under **Manage** and click **Go**.

2. In D3 enter `=SUMPRODUCT($B$2:$C$2,B3:C3)` and fill through D5. Enter capacities 100 and 80 in E4:E5.
3. Open `Data > Solver`. Set **Set Objective** to D3, select **Max**, and set **By Changing Variable Cells** to B2:C2.

![Feasible region and optimal integer point](./assets/solver.svg)

4. Click **Add** for each constraint. Set `D4:D5 <= E4:E5`, `B2:C2 >= 0` and `B2:C2` to **int**.

5. Choose **Simplex LP**, then **Solve**. Use **Keep Solver Solution** for the optimum (40,20) or **Restore Original Values** to discard it. Both upper bounds are reached and the objective is 1600.

![SUMPRODUCT evaluates each constraint and the objective](./assets/solver-production-mix.svg)
