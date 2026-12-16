---
name: libreoffice-calc-regression
title: "Regression inputs and diagnostics"
description: "Set explanatory ranges, response values and residual output."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Regression", "Residuals", "Statistics"]
sources:
  - title: "Regression Analysis"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/statistics_regression.html"
  - title: "Trend Lines"
    url: "https://help.libreoffice.org/latest/en-US/text/schart/01/04050100.html"
---

# Regression inputs and diagnostics

Open `Data > Statistics > Regression`. Reserve a blank output area for the analysis tables.

1. Specify the X range of explanatory variables and one Y response series. Keep observations aligned and mark headers if included.

2. Set grouping by columns or rows. Choose linear, logarithmic or power regression. Logarithmic transformations require positive inputs on transformed axes.

![Inputs · Model · Diagnostics](./assets/calc-regression.svg)

3. Select confidence level and residual output as needed. Forcing the intercept to zero constrains the fitted relationship.

4. Read coefficients alongside standard errors and R². A pattern in residuals can reveal curvature that a single fit statistic hides.
