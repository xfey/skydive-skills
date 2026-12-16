---
name: gws-named-ranges
title: "Named ranges and reference changes"
description: "Give a cell block a stable name and redirect dependent formulas from the sidebar."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Named ranges", "References"]
sources:
  - title: "Name a range of cells"
    url: "https://support.google.com/docs/answer/63175?hl=en"
---

# Named ranges and reference changes

**Sheets → select cells → Data → Named ranges**

- Select B2:B50, type `unit_cost` in the sidebar and check the tab and range next to the grid icon. Click **Done**.

- Use letters, numbers and underscores, up to 250 characters. Avoid spaces, a leading digit, TRUE or FALSE prefixes and addresses such as A1 or R1C1.

- Enter `=AVERAGE(unit_cost)` on another tab in the same file. Leave the name unquoted so Sheets resolves the range.

![B2:B50 → Original · unit_cost → Same name · B2:B100 → Expanded](./assets/diagram.svg)

- Use the name box dropdown at the upper left to jump to the named cells. Choose **Manage named ranges** to reopen the sidebar.

- Click **Edit**, change B2:B50 to B2:B100 with the range picker and click **Done**. Every formula using the name follows the new extent.

- Removing the name leaves the data but breaks formulas using that name. Replace those references before **Delete range → Remove**.
