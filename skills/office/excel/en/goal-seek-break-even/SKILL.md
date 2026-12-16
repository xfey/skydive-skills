---
name: excel-goal-seek-break-even
title: "Goal Seek for a single changing input"
description: "Work backward from a formula target, keep or revert the solution and check integer boundaries."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Goal Seek, What-If Analysis, target value]
sources:
  - title: "Use Goal Seek to find the result you want by adjusting an input value | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/use-goal-seek-to-find-the-result-you-want-by-adjusting-an-input-value"
  - title: "Goal Seek in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/goal-seek.html"
---

# Goal Seek for a single changing input

Goal Seek adjusts one numeric input until a dependent formula reaches a target. For a linear example set B2:B5 to 35, 23, 1000 and 50. Only B5 will change.

1. Enter `=(B2-B3)*B5-B4` in B6. Keep the changing cell B5 numeric. The set cell B6 must contain a formula that depends on B5 directly or indirectly.

2. Choose `Data > What-If Analysis > Goal Seek`. Set **Set cell** to B6 and **To value** to 0.
3. Set **By changing cell** to B5 and click **OK**. The status dialog reports the target and the current value. With nonlinear formulas, different starting values can yield different roots.

![Goal Seek adjusts B5 until B6 reaches zero](./assets/goal.svg)

4. **OK** retains the solution (about 83.333). **Cancel** restores the previous input (50). Display rounding changes neither the stored input nor the formula result.

5. Goal Seek has no integer constraint. Here 83 gives −4 and 84 gives 8. For constrained optimization use `Data > Solver` and add an **int** constraint.

![The fractional solution falls between adjacent integers](./assets/goal-seek-break-even.svg)
