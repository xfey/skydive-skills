---
name: tableau-combined-sets
title: "Combined sets and directional differences"
description: "Combine two sets from one dimension and distinguish shared members from either directional remainder."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Combined set", "Intersection", "Union", "Difference"]
sources:
  - title: "Tableau · Create Sets"
    url: "https://help.tableau.com/current/pro/desktop/en-us/sortgroup_sets_create.htm"
  - title: "Tableau · Set Actions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/actions_sets.htm"
---

# Combined sets and directional differences

A combined set follows changes to its inputs. Its result can drive a color, a filter or a Boolean calculation.

1. In the **Data** pane select two sets based on the same dimension with `⌘+Click` (Windows `Ctrl+Click`). Right-click and choose **Create Combined Set**.

2. Choose **All Members in Both Sets** for union. An overlapping member is included once. **Shared Members in Both Sets** keeps only the intersection.

![Union · Intersection · A only · B only](./assets/controls.svg)

3. Use **Except Shared Members** and specify which set supplies the remainder. Reversing the order changes `A − B` to `B − A`.

4. Place the combined set on **Color** in In/Out mode. Change the input through a set control or action to compare membership without removing the complement.
