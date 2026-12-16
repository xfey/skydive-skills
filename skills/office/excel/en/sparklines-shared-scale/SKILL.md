---
name: excel-sparklines-shared-scale
title: "Sparkline groups, shared axis bounds and point markers"
description: "Compare multiple rows on a common scale and mark each series minimum."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Sparklines, line, shared axis, low point]
sources:
  - title: "Use sparklines to show data trends | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/use-sparklines-to-show-data-trends"
  - title: "Sparklines in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/sparklines.html"
---

# Sparkline groups, shared axis bounds and point markers

A sparkline group can share one pair of axis limits. Each source row maps to one destination cell. Use B2:G4 for three series and H2:H4 for the sparklines.

1. Select H2:H4 and choose `Insert > Sparklines > Line`. Set **Data Range** to B2:G4 and **Location Range** to H2:H4.

2. Select the sparklines. If created separately, choose `Sparkline > Group` so formatting applies to the set.
3. Under `Sparkline > Axis > Vertical Axis Minimum Value Options` select **Same for All Sparklines**. Repeat under **Vertical Axis Maximum Value Options**.

![The same vertical scale applies to all three series](./assets/sparklines-shared-scale.svg)

4. Check **Low Point** under **Show**. Use `Marker Color > Low Point` for a contrasting color. Widen H to separate the markers.

5. Choose **Automatic for Each Sparkline** to emphasize changes within each row. Keep both limits shared to compare absolute levels across rows.
