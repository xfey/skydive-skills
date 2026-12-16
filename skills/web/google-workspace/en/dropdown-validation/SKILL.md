---
name: gws-dropdown-validation
title: "Dropdown sources and invalid input"
description: "Choose a fixed list or a live source range, enable multiple selections and control invalid values."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Data validation", "Dropdowns"]
sources:
  - title: "Create an in-cell dropdown list"
    url: "https://support.google.com/docs/answer/186103?hl=en"
---

# Dropdown sources and invalid input

**Sheets → select input cells → Data → Data validation → Add rule**

- Check **Apply to range** for the cells that receive the menu. **Insert → Dropdown** also opens a rule for the selection.

- Under **Criteria → Dropdown**, type an item, choose its color and click **Add another item** for each additional value.

- For a maintained list use **Dropdown (from a range)** and select a source such as `Lists!A2:A20`. Exclude its heading and keep it outside the input range.

![Dropdown → Typed options · From a range → Lists!A2:A20 · Multiple selections → Chip style](./assets/diagram.svg)

- Choose **Chip** for colored choices. **Allow multiple selections** requires chips. Trim leading and trailing spaces. Mobile clients cannot select multiple items.

- In **Advanced options**, invalid values are rejected by default. Select **Show a warning** to retain out-of-list entries with a warning.

- Click **Done**. To maintain a range-backed menu, edit its source cells. Reopen **Data validation** to change the target or remove the rule.
