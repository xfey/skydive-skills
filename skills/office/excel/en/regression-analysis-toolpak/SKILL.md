---
name: excel-regression-analysis-toolpak
title: "Analysis ToolPak linear regression and residual plots"
description: "Set dependent and independent ranges, interpret coefficients and inspect the residual output."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Analysis ToolPak, Regression, coefficients, residuals]
sources:
  - title: "Load the Analysis ToolPak in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/load-the-analysis-toolpak-in-excel"
  - title: "Use the Analysis ToolPak to perform complex data analysis | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/use-the-analysis-toolpak-to-perform-complex-data-analysis"
  - title: "Regression Analysis in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/regression.html"
---

# Analysis ToolPak linear regression and residual plots

The Regression tool fits a dependent variable Y to one or more predictors X. Example headers are X and Y, with A2:A6 containing 1, 2, 3, 4, 5 and B2:B6 containing 13, 13, 16, 17, 21.

1. Enable **Analysis ToolPak** under `Tools > Excel Add-ins` on Mac. On Windows choose `File > Options > Add-ins > Manage: Excel Add-ins > Go`.

2. Choose `Data > Data Analysis > Regression`. Set **Input Y Range** to B1:B6 and **Input X Range** to A1:A6. Check **Labels**.
3. Select **New Worksheet Ply**, **Residuals** and **Residual Plots**. Leave **Constant is Zero** unchecked and confirm.

![Residuals measure vertical distance from the fit](./assets/regression-analysis-toolpak.svg)

4. Read **Coefficients** for Intercept and X. On the input sheet enter `=10+2*A2` in C2 for this example and `=B2-C2` in D2. Fill down.

5. Positive residuals mean observed values exceeded the fitted line. Look for curves or changing spread in a larger sample. Rerun the tool after changing the source.
