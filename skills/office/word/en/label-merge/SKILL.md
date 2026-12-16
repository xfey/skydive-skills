---
name: word-label-merge
title: "Mailing label grids and Next Record rules"
description: "Populate a label grid from one cell design and advance exactly once between adjacent records."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Labels", "Update Labels", "Next Record", "Mail Merge"]
sources:
  - title: "Print labels for your mailing list | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/training/print-labels-for-your-mailing-list"
  - title: "Set the rules for a mail merge | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/set-the-rules-for-a-mail-merge"
---

# Mailing label grids and Next Record rules

A **Labels** merge uses a table. The first cell reads the current record and later cells need a **Next Record** field before their data.

1. Choose `Mailings > Start Mail Merge > Labels`. Match **Label vendors** and **Product number** to the sheet or define **New Label** with pitch, margins and row count.

2. Connect a sheet through **Select Recipients**. Use `Table Layout > View Gridlines` to reveal cells. Place **Insert Merge Field** values, breaks and paragraph spacing in the first label only.

![One advance per subsequent label](./assets/label-merge.svg)

3. Choose **Update Labels** to propagate the first cell. The first has no advance field. Each later cell should start with one `«Next Record»`, available from **Rules**. A duplicate skips a row.

4. Switch on **Preview Results** to inspect adjacent records. After changing the first label, update labels again before **Finish & Merge**. Propagation replaces custom edits in later cells.
