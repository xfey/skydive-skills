---
name: acrobat-choice-fields
title: "Dropdown labels, export values and list selection"
description: "Map visible items to stable codes and decide when a selection updates dependent fields."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Dropdown", "List box", "Export Value", "Multiple Selection"]
sources:
  - title: "Field specific properties"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-properties.html"
  - title: "Field formatting options"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-formatting.html"
---

# Dropdown labels, export values and list selection

Map visible items to stable codes and decide when a selection updates dependent fields.

1. In `All tools > Prepare a form` add a **Dropdown** or **List box**, then double-click it and open **Options**. Enter the visible **Item**, a separate **Export Value** and choose **Add** for each pair.

2. When the export value is empty the item text serves as the value. Use stable codes for translated labels. Reorder the **Item List** with **Up** and **Down** or use **Sort Items** for automatic sorting.

![Item → Express · Export Value → EX · Multiple Selection → EX + AM](./assets/choice-fields.svg)

3. **Allow user to enter custom text** on a dropdown permits values outside the list. **Multiple Selection** on a list box permits several items. A script expecting one code must handle that difference.

4. Enable **Commit selected value immediately** for calculations that must react to a click. Otherwise the change is usually committed when focus leaves the control. Use **Preview** to observe the dependent value.
