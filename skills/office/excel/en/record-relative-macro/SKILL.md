---
name: excel-record-relative-macro
title: "Macro Recorder relative references and storage options"
description: "Record offsets from the active cell and choose between a macro-enabled file and the Personal Macro Workbook."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Macro Recorder, relative references, VBA, xlsm]
sources:
  - title: "Automate tasks with the Macro Recorder | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/automate-tasks-with-the-macro-recorder"
  - title: "Run a macro in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/run-a-macro-in-excel"
  - title: "Copy your macros to a Personal Macro Workbook | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/copy-your-macros-to-a-personal-macro-workbook"
  - title: "Excel 录制宏并查看宏代码 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-record-macro/"
  - title: "Macro Recorder in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/vba/examples/macro-recorder.html"
---

# Macro Recorder relative references and storage options

**Use Relative References** records offsets from the active cell. Show **Developer** under `Excel > Preferences > Ribbon & Toolbar` on Mac or `File > Options > Customize Ribbon` on Windows.

1. Select A2, the leftmost of three headings. On **Developer**, turn on **Use Relative References** before recording.

2. Choose `Developer > Record Macro`. Name it **StyleBand** and set **Store macro in** to **This Workbook**. Click **OK**.
3. Hold Shift and press Right Arrow twice to extend the selection. Apply **Bold** and a fill color from **Home**. Choose `Developer > Stop Recording`.

![The selection extends two columns from its anchor](./assets/record-relative-macro.svg)

4. Select D8 and choose `Developer > Macros > StyleBand > Run`. D8:F8 should receive the style. If A2:C2 changes again, check the relative-reference toggle and rerecord.

5. Turn off relative recording when done. Save as **Excel Macro-Enabled Workbook (.xlsm)** to keep VBA. For reuse across workbooks choose **Personal Macro Workbook** when recording and save it when quitting Excel.
