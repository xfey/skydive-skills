---
name: excel-histogram-bin-limits
title: "Histogram bin widths and overflow thresholds"
description: "Set fixed intervals and check which bins include observations exactly on a boundary."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Histogram, bin width, outliers, frequency]
sources:
  - title: "Create a histogram | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/create-a-histogram"
  - title: "Histogram in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/histogram.html"
---

# Histogram bin widths and overflow thresholds

A Histogram bins raw numeric observations. For the boundary examples, A2:A13 contains 5, 8, 10, 12, 15, 18, 19, 20, 23, 26, 30 and 55.

1. Select the raw observations. Choose `Insert > Insert Statistic Chart > Histogram`. On Mac use `Insert > Statistical > Histogram`.

2. Right-click the horizontal axis and choose `Format Axis > Axis Options`. Set **Bin width** to 10.
3. Enable **Underflow bin** at 10 and **Overflow bin** at 30. The first group includes 10 and the last contains only values above 30.

![The overflow bin includes only values above 30](./assets/histogram-bin-limits.svg)

4. Check the second interval with `=COUNTIFS(A2:A13,">10",A2:A13,"<=20")`. It includes 20 and excludes 10, giving a count of five.

5. **Number of bins** adjusts widths to the data range. Use **Bin width** and matching thresholds for comparable axes across samples. Bar heights represent counts.
