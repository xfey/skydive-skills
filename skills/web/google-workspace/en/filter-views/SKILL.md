---
name: gws-filter-views
title: "Filter views and shared filters"
description: "Sort privately, save named views and send a URL that opens one specific filter."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Filter views", "Filters"]
sources:
  - title: "Sort & filter your data"
    url: "https://support.google.com/docs/answer/3540681?hl=en"
  - title: "Filter charts and tables with Slicers"
    url: "https://support.google.com/docs/answer/9245556?hl=en"
---

# Filter views and shared filters

**Sheets → select the full range → Data → Create filter view**

- Include the header and every related column. Use a header’s filter icon to sort or choose **Filter by condition** or **Filter by values**.

- A filter view changes only your display. Editing a visible cell still changes the shared data. Viewers can create temporary views but cannot save them.

- Editors can click **Save view**, give it a name and save. Use the top-right **Close** to exit and **Data → Change view** to reopen it.

![Mode / Visible to / Saved / Editor · Filter / All / Yes / Required · View / Self / Optional / To save · Slicer / Self / Default / To add](./assets/diagram.svg)

- Only one view is active at a time. Other users with file access can open saved views. Copy the browser URL while a saved view is active to share that view.

- **Data → Create a filter** applies a shared filter visible to everyone. Editors can change it or use **Data → Remove filter**.

- For interactive charts use **Data → Add a slicer**. Its selections stay personal unless saved as the default.
