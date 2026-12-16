---
name: ga4-share-export
title: "Report links, PDF, CSV and Google Sheets"
description: "Choose a live report link or a portable copy and account for tabular row limits."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Report Tools", "Share this report", "Report links, PDF, CSV and Google Sheets"]
sources:
  - title: "Share & export reports"
    url: "https://support.google.com/analytics/answer/9317657?hl=en"
---

# Report links, PDF, CSV and Google Sheets

**Reports → Open report → Share this report**

1. With at least Viewer access, set the date range, primary dimension and filters. Open the share icon at the top right of the report.

2. For an interactive view choose **Share Link → Copy link**. Recipients need access to the property. Copying the link does not grant a role.

3. For a fixed visual record choose **Download file → Download PDF**. The snapshot will not refresh as Analytics processes later events.

![Share link → Property access → Online report · Download PDF → Charts and layout → Snapshot · CSV or Sheets → Tabular data → ≤ 100,000 rows](./assets/share-export.svg)

4. For rows choose **Download CSV** or **Export to Google Sheets** under **Download file**. Both exports include up to 100,000 rows.

5. At the cap, filter into nonoverlapping sets before exporting again. Avoid adding user totals across date slices because returning users can appear in both.
