---
name: tableau-navigation-actions
title: "Go to Sheet and field-driven URL actions"
description: "Route a mark to a workbook destination or substitute its field values into a URL."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Go to Sheet", "Go to URL", "Web Page"]
sources:
  - title: "Tableau · Actions and Dashboards"
    url: "https://help.tableau.com/current/pro/desktop/en-us/actions_dashboards.htm"
  - title: "Tableau · URL Actions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/actions_url.htm"
  - title: "Tableau · Running Actions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/actions_running.htm"
---

# Go to Sheet and field-driven URL actions

A navigation action uses a mark as the trigger. A URL action can also substitute data from that mark.

1. Choose **Dashboard → Actions → Add Action → Go to Sheet**. Select source sheets and one target. Use **Select** with **Single-select only** or **Menu** for deliberate navigation.

2. To pass a key to the destination, also define a filter action mapping that key. Navigation alone changes the active sheet.

![Source mark · Go to Sheet · Go to URL](./assets/controls.svg)

3. For an external link choose **Add Action → Go to URL**. Use **Insert** to add a field from the source mark. Encode unsupported URL characters and specify a delimiter if multiple values are allowed.

4. Choose a new browser tab or a dashboard **Web Page Object**. **Hover** can repeatedly replace embedded content. For **Menu**, the action name becomes the tooltip link.
