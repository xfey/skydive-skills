---
name: tableau-layout-containers
title: "Tiled layout containers, fixed sizes and padding"
description: "Nest horizontal and vertical containers, distribute sibling views and separate inner and outer spacing."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Horizontal", "Vertical", "Item Hierarchy", "Padding"]
sources:
  - title: "Tableau · Size and Lay Out Your Dashboard"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dashboards_organize_floatingandtiled.htm"
  - title: "Tableau · Format Dashboard Objects"
    url: "https://help.tableau.com/current/pro/desktop/en-us/Formatting_Dashboard_Objects.htm"
  - title: "Tableau · Create a Dashboard"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dashboards_create.htm"
---

# Tiled layout containers, fixed sizes and padding

Tiled objects share space with siblings. A horizontal container arranges children side by side and a vertical one stacks them.

1. Choose **Tiled** under **Dashboard → Objects**. Drag in a **Vertical** container for a header and body, then drop a **Horizontal** container below the header inside it.

2. In **Layout → Item Hierarchy**, select the parent to see its outline. Drop sheets inside that outline. Use the parent’s **Distribute Evenly** command to equalize sibling sizes.

![Vertical · Horizontal · Padding](./assets/controls.svg)

3. To reserve a strip use **Fix Width** on a horizontal child or **Fix Height** on a vertical child. Leave a flexible sibling to absorb remaining space.

4. In **Layout**, **Outer Padding** separates borders from neighbors. **Inner Padding** separates content from its border. Unlink sides for asymmetric insets.
