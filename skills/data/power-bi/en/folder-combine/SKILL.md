---
name: power-bi-folder-combine
title: "Folder Combine and the generated function"
description: "Filter the file list and edit the sample transformation applied to each binary."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Power Query", "Folder", "Combine Files", "Custom function"]
sources:
  - title: "Combine files (binaries) in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-combine-binaries"
  - title: "Combine files overview | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/combine-files-overview"
---

# Folder Combine and the generated function

The folder connector returns one row per file. Combining invokes a function once per retained binary.

1. Choose **Get data → File → Folder → Connect**, enter the path and choose **Transform data**.

2. Filter `Extension` and `Folder Path` before combining. Exclude temporary names and unrelated subfolders.

![Binary to rows](./assets/controls.svg)

3. Select the combine icon on `Content`. In **Combine Files** choose a representative file and, for workbooks, the shared sheet or table.

4. Edit the generated sample query for header promotion, trimming and type conversions. Its linked function receives each file as a binary argument.

5. In the folder query retain the filename through expansion. If the sample schema changes, revisit the expanded column list and subsequent type step.
