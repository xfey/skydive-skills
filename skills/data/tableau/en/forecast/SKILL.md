---
name: tableau-forecast
title: "Exponential smoothing and forecast intervals"
description: "Set the time grain, exclude incomplete periods and compare smoothing models and uncertainty."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Forecast", "Seasonality", "Prediction interval"]
sources:
  - title: "Tableau · Create a Forecast"
    url: "https://help.tableau.com/current/pro/desktop/en-us/forecast_create.htm"
  - title: "Tableau · Configure Forecast Options"
    url: "https://help.tableau.com/current/pro/desktop/en-us/forecast_options.htm"
  - title: "Tableau · How Forecasting Works in Tableau"
    url: "https://help.tableau.com/current/pro/desktop/en-us/forecast_how_it_works.htm"
  - title: "Tableau · Review Forecast Descriptions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/forecast_describe.htm"
---

# Exponential smoothing and forecast intervals

Exponential smoothing weights recent observations and can include trend and repeating seasonal components.

1. Build a time series with a continuous date and a measure. Choose **Analysis → Forecast → Show Forecast**. Remove table calculations and totals if forecasting is unavailable.

2. Open **Forecast Options**. Set **Forecast Length** to an exact period count or an end date. Under **Source Data**, adjust aggregation and **Ignore last** to exclude an incomplete final interval.

![Source Data · Seasonality · Forecast](./assets/controls.svg)

3. Start with **Automatic**. Choose **Custom** to use additive seasonality for roughly fixed swings or multiplicative seasonality for swings proportional to a positive level.

4. Show prediction intervals to display uncertainty around future marks. In **Analysis → Forecast → Describe Forecast** inspect the selected model, season length and errors such as MAE.
