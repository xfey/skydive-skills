---
name: tableau-field-properties
title: "Data pane roles, aliases and default properties"
description: "Separate a field’s name, member labels, display role and default behavior in new views."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Aliases", "Default Properties", "Image Role", "Folders"]
sources:
  - title: "Tableau · Organize and Customize Fields in the Data Pane"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datafields_dwfeatures.htm"
  - title: "Tableau · Edit Default Settings and Properties for Fields"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datafields_fieldproperties.htm"
  - title: "Tableau · Create Aliases to Rename Members in the View"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datafields_fieldproperties_aliases_ex1editing.htm"
  - title: "Tableau · Add Web Images Dynamically to Worksheets"
    url: "https://help.tableau.com/current/pro/desktop/en-us/image_role.htm"
---

# Data pane roles, aliases and default properties

The **Data** pane stores reusable field settings for the workbook. Renaming a field changes its caption across sheets.

1. Choose **Group by Folder** in the pane menu. Use **Folders → Create Folder** on selected fields to organize them without changing table relationships.

2. Right-click a discrete dimension and choose **Aliases**. Edit the display value for each member. The source key used for matching stays intact.

![Aliases · Aggregation · Image Role](./assets/controls.svg)

3. Under **Default Properties** choose **Aggregation** for a measure or **Sort** for a dimension. Use **Number Format** for reusable units. Existing pills can override defaults.

4. For a discrete dimension containing direct web image URLs choose **Image Role → URL**. Place it on **Rows** or **Columns** for image headers and keep a descriptive text field alongside.
