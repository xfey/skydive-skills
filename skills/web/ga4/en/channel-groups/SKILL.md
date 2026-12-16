---
name: ga4-channel-groups
title: "Custom channel groups and UTM rule order"
description: "Classify tagged campaigns with first-match rules and compare historical channel assignments."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Events & Fields", "Channel groups", "Create new channel group", "utm_source", "utm_medium"]
sources:
  - title: "Custom channel groups"
    url: "https://support.google.com/analytics/answer/13051316?hl=en"
  - title: "Default channel group"
    url: "https://support.google.com/analytics/answer/9756891?hl=en"
---

# Custom channel groups and UTM rule order

**Admin → Data display → Channel groups → Create new channel group**

1. The **Default channel group** has Google-defined rules. Create a named copy of the default or another existing group. Use the default group as a baseline.

2. Choose **Add new channel → Add condition group**. For `utm_source=news&utm_medium=email`, combine **Source** equals `news` AND **Medium** equals `email`.

3. **Save channel → Reorder**. Drag specific rules above broad ones. The first matching channel wins. Click **Apply → Save group**.

![Input → utm_medium=email → source=news · Rule 1 → news AND email → Newsletter · Rule 2 → Any email → Remaining traffic](./assets/channel-groups.svg)

4. In **Reports → Acquisition → Traffic acquisition** choose the session version of the group. Add Session source / medium to inspect unmatched traffic.

5. Custom group rules can reclassify historical reporting. Changing the **Primary channel group** with the pencil populates that primary dimension prospectively.
