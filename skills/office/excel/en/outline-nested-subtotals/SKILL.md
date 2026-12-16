---
name: excel-outline-nested-subtotals
title: "Nested Subtotal groups and worksheet outline levels"
description: "Sort outer and inner keys, preserve existing subtotals and expand or remove outline levels."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Subtotal, Outline, grouping, nested totals]
sources:
  - title: "Insert subtotals in a list of data in a worksheet | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/insert-subtotals-in-a-list-of-data-in-a-worksheet"
  - title: "Group or ungroup data in a PivotTable | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/group-or-ungroup-data-in-a-pivottable"
---

# Nested Subtotal groups and worksheet outline levels

The **Subtotal** command inserts SUBTOTAL formulas at each change in a sorted field. Use a plain range with Group, Subgroup and Amount headers. The command is disabled inside an Excel table.

1. Click in the list and choose `Data > Sort`. Sort by Group, then **Add Level** for Subgroup. Keep each group contiguous.

2. Choose `Data > Subtotal`. Set **At each change in** to Group, **Use function** to Sum and **Add subtotal to** to Amount.
3. Keep **Summary below data** enabled and confirm. Reopen **Subtotal** and change the grouping field to Subgroup.

![Expand one level at a time](./assets/outline-nested-subtotals.svg)

4. Clear **Replace current subtotals** on the second pass to retain the outer groups. Keeping it checked replaces the previous grouping.

5. Click outline level 2 for outer totals, 3 for both grouping levels and 4 for detail. Use `Data > Subtotal > Remove All` before changing the sort order.
