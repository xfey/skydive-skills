---
name: github-web-project-insights
title: "Insights charts and numeric aggregation"
description: "Compare current totals or track changes in issue state over time."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Projects v2", "Insights", "Charts", "Time"]
sources:
  - title: "GitHub Docs · About insights for Projects"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/viewing-insights-from-your-project/about-insights-for-projects"
  - title: "GitHub Docs · Creating charts"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/viewing-insights-from-your-project/creating-charts"
  - title: "GitHub Docs · Configuring charts"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/viewing-insights-from-your-project/configuring-charts"
---

# Insights charts and numeric aggregation

1. Open the project’s **Insights** icon → **New chart**. Rename the chart from its name menu and enter a filter such as `is:issue` above it.

2. Click **Configure → Layout** and select a chart type. Use a bar chart to compare discrete categories.

3. For a current snapshot choose **X-axis → Status**. **Group by** subdivides each status using a second field such as Priority.

![Todo → 3 · Active → 5 · Done → 8](./assets/project-insights.svg)

4. The default count measures items. For estimates choose **Y-axis** and a sum, average, minimum or maximum, then select the number field.

5. Choose **X-axis → Time** for historical state changes. These follow issue and PR state, so an arbitrary custom field cannot supply a full change history.

6. Click **Save changes**. Insights excludes archived and deleted items, which can change totals after project cleanup.
