---
name: tableau-publish-workbook
title: "Publish workbooks to Tableau Server or Cloud"
description: "Choose project, sheet visibility, connection ownership and refresh behavior during publication."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Publish Workbook", "Authentication", "Refresh", "Permissions"]
sources:
  - title: "Tableau · Comprehensive Steps to Publish a Workbook"
    url: "https://help.tableau.com/current/pro/desktop/en-us/publish_workbooks_howto.htm"
  - title: "Tableau · Publish a Data Source"
    url: "https://help.tableau.com/current/pro/desktop/en-us/publish_datasources.htm"
  - title: "Tableau · Set Credentials for Accessing Your Published Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/publishing_sharing_authentication.htm"
  - title: "Tableau · Schedule Extract Refreshes as You Publish a Workbook"
    url: "https://help.tableau.com/current/pro/desktop/en-us/publish_workbooks_schedules.htm"
---

# Publish workbooks to Tableau Server or Cloud

Workbook publication creates a hosted view. A separately published data source can serve multiple workbooks.

1. Choose **Server → Publish Workbook**, sign in to the target Server or Cloud site and select a project and workbook name. Review inherited project permissions.

2. Under **Sheets** choose visible sheets and whether to show tabs. Use **Preview Device Layouts** where available. Include external files when local dependencies must travel.

![Workbook · Published source · Refresh](./assets/controls.svg)

3. Open **Data Sources → Edit** to embed a source or publish it separately. Choose viewer prompts or embedded authentication according to who should connect.

4. For scheduled extracts choose **Embed password** or **Allow refresh access** where supported. Click **Publish** and configure the schedule on the site. Cloud may require Bridge for private network data.
