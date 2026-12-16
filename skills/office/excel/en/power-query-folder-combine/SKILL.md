---
name: excel-power-query-folder-combine
title: "Power Query folder imports and sample file transformations"
description: "Filter files before combining, edit the shared transformation and retain source filenames on refresh."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [windows]
tags: [Power Query, From Folder, Combine Files, sample file, refresh]
sources:
  - title: "Import data from a folder with multiple files (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/import-data-from-a-folder-with-multiple-files-power-query"
  - title: "Import and shape data in Excel for Mac (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/import-and-shape-data-in-excel-for-mac-power-query"
---

# Power Query folder imports and sample file transformations

On Windows, **From Folder** enumerates files, including subfolders. Each .xlsx file in the example contains an Excel table named **DataSet** with matching headers. Keep the output workbook outside the source folder.

1. Choose `Data > Get Data > From File > From Folder`. Browse to the folder and choose **Transform Data** to inspect the list before combining.

2. Filter **Extension** to .xlsx. Exclude names starting with a tilde and restrict **Folder Path** if subfolders contain archives.
3. Click the combine icon on **Content**. In **Combine Files**, choose a representative **Sample File**, select the DataSet table and confirm.

![One sample transformation handles every file](./assets/folder.svg)

4. In **Transform Sample File**, filter out blank keys. In the combined query keep **Source.Name** and set Amount to **Decimal Number**.

5. Choose `Home > Close & Load`. Drop in the next file and use `Data > Refresh All`. Microsoft 365 for Mac can refresh folder queries with access to the path. Create this connector on Windows.

![The same sample step runs on each file](./assets/power-query-folder-combine.svg)
