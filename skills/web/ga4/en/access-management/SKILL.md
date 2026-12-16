---
name: ga4-access-management
title: "Account and property roles and data restrictions"
description: "Grant access at the intended level and trace inherited roles or missing financial metrics."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Diagnostics & Admin", "Account access management / Property access management", "Account and property roles and data restrictions"]
sources:
  - title: "Add, edit, and delete Analytics users and user groups"
    url: "https://support.google.com/analytics/answer/9305788?hl=en"
  - title: "Access and data-restriction management"
    url: "https://support.google.com/analytics/answer/9305587?hl=en"
---

# Account and property roles and data restrictions

**Admin → Account access management / Property access management**

1. An **Administrator** can manage users. Choose the account to cover its properties or select one property. Click **+ → Add users** and enter the user’s Google Account email.

2. **Editor** manages property configuration without user administration. **Marketer** manages audiences, events and key events.

3. **Analyst** can share explorations. **Viewer** can read reports, apply comparisons and create personal explorations. Select the role matching the required controls.

![Account → Inherited roles → All properties · Property → Direct roles → One property · Effective access → Combined grants → Data restrictions](./assets/access-management.svg)

4. Apply **No Cost Metrics** or **No Revenue Metrics** when needed. Choose whether to notify by email and click **Add**. For existing users open the row, change direct permissions and save.

5. Inspect effective access including account and group grants. Removing a property role leaves inherited access intact. Change inherited grants at their source.
