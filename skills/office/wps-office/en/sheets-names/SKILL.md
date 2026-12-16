---
name: wps-office-sheets-names
title: "Named ranges and reference locks"
description: "Define workbook names and predict which references move during fill."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Name Manager", "Relative", "Mixed", "Absolute"]
sources:
  - title: "Guide to Using the Name Manager Feature in WPS Sheets for Mac"
    url: "https://help.wps.com/c/wps-sheets-formulas-functions/2119729192390668289-guide-to-using-the-name-manager-feature-in-wps-sheets-for-mac"
  - title: "WPS Sheets Name Manager Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-formulas-functions/2104459971277737986-wps-sheets-name-manager-feature-user-guide"
  - title: "Relative reference, absolute reference, and mixed reference"
    url: "https://www.wps.com/academy/relative-reference-absolute-reference-and-mixed-reference/1861725/"
---

# Named ranges and reference locks

Select a range and type a name in the **Name Box**. Press Return (Windows Enter). For scope use `Formulas > Name Manager` or `⌘F3` (`Ctrl+F3`).

1. Choose **New**, enter a name such as Rates and point it to `=Sheet1!$B$2:$B$9`. Avoid spaces and names that resemble cell addresses.

2. A workbook name is available across sheets. A sheet-scoped name can override the same workbook name locally.

![Relative · Mixed · Absolute](./assets/sheets-names.svg)

3. While editing a reference use `Fn+F4` (`F4`) where assigned, or type dollar signs. `$A2` fixes the column and `B$1` fixes the row.

4. Fill `=$A2*B$1` from B2 to C3. The expression becomes `=$A3*C$1` because only the unlocked coordinates shift.
