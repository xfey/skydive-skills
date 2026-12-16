---
name: excel-data-model-relationships
title: "Data Model relationships and multi-table PivotTables"
description: "Map foreign keys to unique primary keys and aggregate related tables in Excel for Windows."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [windows]
tags: [Data Model, relationships, PivotTable, foreign key]
sources:
  - title: "Create a relationship between tables in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/create-a-relationship-between-tables-in-excel"
  - title: "Power Pivot - overview and learning | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/power-pivot-overview-and-learning"
---

# Data Model relationships and multi-table PivotTables

A relationship propagates filters from a unique lookup key to matching detail rows. In Excel for Windows use **LookupData** (ID, Group) and **Detail** (RefID, Amount). On Mac use Power Query Merge and expand the group field before creating a regular PivotTable.

1. Make **LookupData[ID]** unique and nonblank. Give both key columns the same type. Preserve padded codes as text on both sides.

2. Choose `Data > Relationships > New`. Set **Table** to Detail and **Column (Foreign)** to RefID.
3. Set **Related Table** to LookupData and **Related Column (Primary)** to ID. Confirm and close **Manage Relationships**.

![One primary key matches multiple foreign keys](./assets/model.svg)

4. Choose `Insert > PivotTable ▾ > From Data Model`. Under **All** drag **LookupData[Group]** to **Rows** and **Detail[Amount]** to **Values** as a sum.

5. A blank group can include unmatched keys. If the grand total repeats for every group, verify the relationship and make sure the grouping field came from LookupData.

![Aggregation by a related field includes an unmatched group](./assets/data-model-relationships.svg)
