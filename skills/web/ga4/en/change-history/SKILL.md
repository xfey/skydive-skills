---
name: ga4-change-history
title: "Account and property change history"
description: "Find who changed a setting and inspect its previous and current values."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Diagnostics & Admin", "Account change history / Property change history", "Account and property change history"]
sources:
  - title: "View the history of account/property changes"
    url: "https://support.google.com/analytics/answer/9305465?hl=en"
---

# Account and property change history

**Admin → Account change history / Property change history**

1. With Editor access choose account history for changes across properties or property history for one configuration. The default table covers the last two years.

2. Click **Add a filter → Time** or type the column name in the filter bar and press **Enter**. Set dates around the first observed difference.

3. Filter by item type such as data stream or Google Ads link. Use **Action** for created, modified or deleted entries. At account level narrow by location.

![Time → Date range → Last 2 years · Object → Data stream → Modified · Changed by → User or system → Inspect details](./assets/change-history.svg)

4. Filter **Changed by** with an email address. Some changes are automated. A deleted user label indicates the original Google Account email is unavailable.

5. Click the information icon in a row to inspect available before and after details. To restore a reversible setting, open the original Admin control. History has no general undo button.
