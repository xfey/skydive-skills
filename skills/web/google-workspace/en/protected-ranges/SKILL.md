---
name: gws-protected-ranges
title: "Protected ranges and sheet exceptions"
description: "Choose a confirmation warning or restrict editing to specific collaborators and leave input cells open."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Protected ranges", "Permissions"]
sources:
  - title: "Protect, hide & edit sheets"
    url: "https://support.google.com/docs/answer/1218656?hl=en"
---

# Protected ranges and sheet exceptions

**Sheets → Data → Protect sheets and ranges → Add a sheet or range**

- Select **Range** and use the grid picker for formula cells such as `Summary!C2:C100`. Give the protection a description.

- For a whole tab choose **Sheet**, select its name and enable **Except certain cells**. List editable input ranges such as `A2:B100`.

- Click **Set permissions → Show a warning when editing this range** for a confirmation prompt. Editors may continue after acknowledging it.

![Warning → Confirm and edit · Restricted → Allowed editors · Sheet exception → Input area](./assets/diagram.svg)

- Choose **Restrict who can edit this range → Only you** or **Custom** to enforce a list. The owner retains access. Click **Done**.

- Reopen an existing entry in the sidebar and use **Change permissions**. Adding a name here does not grant file-level editing access.

- Protection leaves data visible and copyable. Hiding a tab is also reversible by editors. For an Office file, convert to Google Sheets if the protection menu is missing.
