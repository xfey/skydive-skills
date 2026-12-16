---
name: excel-waterfall-profit-bridge
title: "Waterfall charts with intermediate totals and connectors"
description: "Set individual data points as totals so intermediate and final values start at the baseline."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Waterfall, Set as Total, connector lines, running totals]
sources:
  - title: "Create a waterfall chart | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/create-a-waterfall-chart"
---

# Waterfall charts with intermediate totals and connectors

**Waterfall** treats each point as a signed change unless it is marked as a total. In A2:A7 use Start, Change A, Change B, Subtotal, Change C and End. Label columns A:B as Item and Value.

1. Enter 100, 40 and -20 in B2:B4. Use `=SUM(B2:B4)` in B5, -10 in B6 and `=B5+B6` in B7. This avoids adding the subtotal twice.

2. Select A1:B7 and choose `Insert > Insert Waterfall or Stock Chart > Waterfall`. On Mac select **Waterfall** in the waterfall chart gallery.
3. Click a column once for the series, then again for a single point. Right-click the first point and choose **Set as Total**. The same option is available in **Format Data Point**.

![Totals touch zero and changes float](./assets/waterfall-profit-bridge.svg)

4. Mark Subtotal and End as totals too. Their bases move to zero. Leave the three signed changes floating.

5. Toggle **Show connector lines** in **Format Data Series**. Connectors mark the running level between adjacent bars. The final change in this example goes from 120 to 110.
