---
name: tableau-groups-hierarchies
title: "Member groups and drillable hierarchies"
description: "Recode selected dimension members or expose successive levels of an ordered field hierarchy."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Groups", "Hierarchy", "Drill down"]
sources:
  - title: "Tableau · Group Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/sortgroup_groups_creating.htm"
  - title: "Tableau · Create Hierarchies"
    url: "https://help.tableau.com/current/pro/desktop/en-us/qs_hierarchies.htm"
  - title: "Tableau · Organize and Customize Fields in the Data Pane"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datafields_dwfeatures.htm"
  - title: "Tableau · About the Marks Card"
    url: "https://help.tableau.com/current/pro/desktop/en-us/buildmanual_shelves.htm"
---

# Member groups and drillable hierarchies

A group adds a derived dimension. A hierarchy organizes existing fields into levels that can be expanded in the view.

1. Right-click a dimension and choose **Create → Group**. Select members, choose **Group** and rename the result. **Include Other** gathers ungrouped members together.

2. Use **Edit Group** to move members or **Ungroup** to dissolve a group. Put the new field on **Color** while retaining the original on **Detail**.

![Members · Group · Hierarchy](./assets/controls.svg)

3. In the **Data** pane drag a finer field onto a broader field and name the hierarchy. Drag levels into broad-to-fine order. The group can sit above its original dimension.

4. Put the upper level on **Rows**. Use `+` to add the next field and `−` to collapse it. Expanding a level normally expands all members together.
