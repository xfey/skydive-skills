---
name: libreoffice-calc-pivot-layout
title: "Pivot Table layout and aggregation"
description: "Place fields on axes, choose measures and control output placement."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Pivot Table", "DataPilot", "Data Fields"]
sources:
  - title: "Creating Pivot Tables"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/datapilot_createtable.html"
  - title: "Editing Pivot Tables"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/datapilot_edittable.html"
  - title: "Data field"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12090105.html"
---

# Pivot Table layout and aggregation

Select the labeled source and choose `Data > Pivot Table > Insert or Edit`. Pivot Table was formerly called **DataPilot**.

1. Use the current selection. Each source column needs a distinct heading. Keep intermediate totals outside the source.

2. Drag categories into **Row Fields** and **Column Fields**. Stacking several fields on one axis creates nested groups in that order.

![Rows · Columns · Data](./assets/calc-pivot-layout.svg)

3. Drag a measure into **Data Fields**. Double-click it to choose Sum, Count or another function. Text mixed with numbers can affect the default.

4. Drag a field to **Filters** to add a selector above the results. Choose an empty output area. Reopen **Properties** on the result to rearrange fields.
