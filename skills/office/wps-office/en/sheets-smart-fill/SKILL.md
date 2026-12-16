---
name: wps-office-sheets-smart-fill
title: "Smart Fill patterns and numeric series"
description: "Choose example-based text extraction or explicit step and stop values."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Smart Fill", "Linear", "Growth"]
sources:
  - title: "WPS Sheets Smart Fill Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459958577385474-wps-sheets-smart-fill-feature-user-guide"
  - title: "Guide to Using Smart Fill in WPS Sheets on Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117805205226041345-guide-to-using-smart-fill-in-wps-sheets-on-mac"
  - title: "WPS Sheets List Function Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459953351282689-wps-sheets-list-function-guide"
---

# Smart Fill patterns and numeric series

In Spreadsheets type one or two expected outputs next to their source rows. Select the examples and use `Home > Fill > Smart Fill` or press `Control+E` (`Ctrl+E`).

1. Include examples of different lengths so WPS can distinguish a delimiter from a fixed character position.

2. Smart Fill writes results. Edit the source later and those values stay put. Use a formula for a live dependency.

![Smart Fill · Linear · Growth](./assets/sheets-smart-fill.svg)

3. For a deterministic sequence select the starting value and open `Home > Fill > Series`. Choose rows for horizontal fill or columns for vertical fill.

4. With start 2 and step 3, a linear series adds 3 each time and a growth series multiplies by 3. Set a stop value to bound the run.
