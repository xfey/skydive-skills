---
name: yt-studio-analytics-export
title: "Content groups and report exports"
description: "Reuse a defined set of uploads and export its current breakdown to CSV or Google Sheets."
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Groups", "CSV", "Google Sheets"]
sources:
  - title: "YouTube Help · Advanced mode for analytics reports"
    url: "https://support.google.com/youtube/answer/9717005?hl=en"
---

# Content groups and report exports

**Analytics → Advanced mode → channel selector → Groups**

- Open **Groups → Create new group**. Name the cohort, select videos and save. An Analytics group is private to reporting and leaves public playlist order unchanged.

- Keep one content type per group and use up to 500 items. Add later uploads explicitly when maintaining a series.

- Choose the group in the selector and open **Compare to** for a second cohort. Match reporting dates and content age before comparing totals.

![Group → Selected content · Report → Filters · dates · Export → CSV · Google Sheets](./assets/diagram.svg)

- Set the breakdown, filters and metric columns. Select **Export current view** at the top right for the displayed report.

- Choose **Google Sheets** for an editable sheet or **Comma-separated values (.csv)** for local analysis. The export captures a snapshot.

- Studio downloads are limited to 500 rows. Split by date or filters for long reports. Avoid summing unique viewers across slices because viewers can overlap.
