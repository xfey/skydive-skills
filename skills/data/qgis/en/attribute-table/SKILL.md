---
name: qgis-attribute-table
title: "Attribute table filters, form view and multi-edit"
description: "Switch row scope and update several attributes across selected features in one form."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Table view", "Form view", "Multi-edit", "Advanced Filter (Expression)", "Show All Features"]
sources:
  - title: "QGIS 3.44 · Attribute table"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/attribute_table.html"
---

# Attribute table filters, form view and multi-edit

The table view compares records across columns. Form view presents one record through the layer’s configured widgets.

1. Press **F6** for the attribute table, **⇧F6** for selected features or **⌘F6** (**Ctrl+F6**) for visible features. Use the lower-right buttons to switch between table and form.

2. In the lower-left dropdown choose **Advanced Filter (Expression)**. Return to **Show All Features** to clear the row restriction. Select target rows explicitly by their headers.

![Rows and editable fields](./assets/controls.svg)

3. With table focus, **⌘F** (**Ctrl+F**) switches to a search form. Here the shortcut searches rows. With main-window focus the same keys open the layer’s provider filter.

4. In the table press **⌘E** (**Ctrl+E**) to toggle editing and click **Toggle multi edit mode**. A mixed-value marker means values differ. Change only fields that should receive one common value.

5. Apply the form changes before changing selection, then save layer edits. Multi-edit supports generated and drag-and-drop forms. Custom UI forms lack this mode.
