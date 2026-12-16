---
name: excel-seasonal-forecast-sheet
title: "Forecast Sheet seasonality, backtesting and FORECAST.ETS"
description: "Set forecast dates and interval bounds, then compare withheld observations with predictions."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Forecast Sheet, FORECAST.ETS, seasonality, confidence interval]
sources:
  - title: "Create a forecast in Excel for Windows | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/create-a-forecast-in-excel-for-windows"
  - title: "FORECAST.ETS function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/forecast-ets-function"
---

# Forecast Sheet seasonality, backtesting and FORECAST.ETS

Forecast Sheet requires a regular time axis. Use 36 consecutive month-start dates in A2:A37 and corresponding numeric observations in B2:B37. A missing observation differs from an observed zero.

1. In Windows select the two columns including headings. Choose `Data > Forecast Sheet` and select the line chart.

2. Expand **Options**. Set **Forecast Start** to the date in A35 to hold out the last three months and **Forecast End** to A37’s date.
3. Under **Seasonality** select **Set Manually** and enter 12 for an annual cycle. Keep **Confidence Interval** at 95% and click **Create**.

![Train on 33 months and compare the final three](./assets/seasonal-forecast-sheet.svg)

4. Compare the last three actuals with predictions. On Mac or Windows use `=FORECAST.ETS(A35,$B$2:$B$34,$A$2:$A$34,12)` in C35 and fill to C37 for the same holdout.

5. For future months recreate the forecast using all observations, or extend dates from A38 and change both training ranges to end at row 37. Wider intervals signal greater uncertainty.
