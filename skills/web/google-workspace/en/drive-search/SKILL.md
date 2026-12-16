---
name: gws-drive-search
title: "Drive search operators and folder scope"
description: "Combine owner, type, date, recipient and starred criteria, then limit results to a folder."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Drive", "Search operators", "Location"]
sources:
  - title: "Search for files in Google Drive"
    url: "https://support.google.com/drive/answer/2375114?hl=en"
---

# Drive search operators and folder scope

**Drive → Search in Drive → Advanced search**

- Type `type:spreadsheet owner:me` in the search bar to restrict results to spreadsheets you own. Combine operators with spaces.

- `to:lee@example.com` finds items shared with that account. `from:lee@example.com` looks for items shared by that person. Ownership is a separate filter.

- Use `before:2025-01-01` or `after:2025-01-01` for modification dates in year-month-day order. For creation dates use `createdbefore:` or `createdafter:` with a date.

![type:spreadsheet → File type · owner:me is:starred → Owner + star · before:2025-01-01 → Modified date](./assets/diagram.svg)

- `is:starred type:spreadsheet owner:me` keeps your starred spreadsheets. Wrap an exact phrase in double quotes or add `-draft` to exclude a word.

- For folder scope choose **Location** in advanced search, browse to the folder and select it. Alternatively right-click a folder → **Search within** and inspect the location chip.

- In a saved `parent:folderID` query, the ID is the part after `/folders/` in a folder URL. Web search may treat `parent:` as text. If there is no location chip, select the folder under **Location**.
