---
name: word-paste-special-excel
title: "Paste Special, embedded Excel objects and links"
description: "Choose a static Word table, an editable workbook copy or a range linked to a saved Excel file."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Paste Special", "Paste Link", "Excel Worksheet Object", "Embed"]
sources:
  - title: "Paste Special | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/paste-special"
  - title: "Insert an object in Word or Outlook | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/insert-an-object-in-word-or-outlook"
---

# Paste Special, embedded Excel objects and links

**Paste Special** determines both the object type and where its editable data resides. Available formats depend on the source and operating system.

1. Save the Excel workbook, copy a range and choose `Edit > Paste Special` on Mac (Windows `Home > Paste > Paste Special`). Choose **Formatted Text (RTF)** where offered to produce a Word table.

2. Choose **Paste > Microsoft Excel Worksheet Object** to embed a copy. Double-click it to edit using Excel. Changes in the original workbook do not propagate to this copy.

![Paste mode and location of editable data](./assets/paste-special-excel.svg)

3. On Windows choose **Paste link** and the worksheet object to reference the saved source. Right-click **Update Link** to refresh. Moving the workbook can break the stored path.

4. Windows `File > Info > Edit Links to Files` can change the source or break a link. Mac offers fewer linked formats and may omit this manager. Choose **Picture** for a fixed visual without editable cells.
