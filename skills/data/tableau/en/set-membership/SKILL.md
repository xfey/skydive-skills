---
name: tableau-set-membership
title: "Fixed selections, computed sets and set controls"
description: "Capture selected members, recalculate membership from conditions or expose an editable set control."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Set", "In/Out", "Show Set", "Top N"]
sources:
  - title: "Tableau · Create Sets"
    url: "https://help.tableau.com/current/pro/desktop/en-us/sortgroup_sets_create.htm"
  - title: "Tableau · Create Sets for Top N and Others"
    url: "https://help.tableau.com/current/pro/desktop/en-us/sortgroup_sets_topn.htm"
---

# Fixed selections, computed sets and set controls

A set gives a Boolean membership test. Both populations remain available when the set is on **Color**.

1. For a fixed set select marks and choose **Create Set** on the tooltip toolbar. Selected combinations stay fixed until membership is edited.

2. For a computed set right-click one dimension and choose **Create → Set**. Choose **Use all** under **General**, then define **Condition** or **Top** rules evaluated against the data.

![Fixed · Computed · Set control](./assets/controls.svg)

3. On a shelf choose **Show In/Out of Set** for two categories or **Show Members in Set** for individual included values. Place the set on **Filters** to restrict the view.

4. Only dynamic sets support controls. Use the set on the sheet or in a calculation there, then right-click it in **Data** and choose **Show Set**. Choose single or multiple selection on the card.
