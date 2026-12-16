---
name: ga4-internal-traffic
title: "Internal IP rules and permanent data filters"
description: "Test an office network label before excluding incoming events from the property."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Collection", "Configure tag settings", "Define internal traffic", "traffic_type"]
sources:
  - title: "Filter out internal traffic"
    url: "https://support.google.com/analytics/answer/10104470?hl=en"
---

# Internal IP rules and permanent data filters

**Admin → Data collection and modification → Data streams → Web → Select stream → Configure tag settings → Show more → Define internal traffic → Create**

1. Name the web rule. Keep `traffic_type=internal` or set a location-specific value. The rule labels traffic. **An active exclusion permanently discards matches.**

2. Select an IP match type and enter the public egress IP or CIDR range. **Add condition** combines networks with OR. Create the rule.

3. Open **Admin → Data collection and modification → Data filters**. Edit the existing internal filter or **Create filter → Internal traffic**. Choose **Exclude** and match the same parameter value.

![IP match → traffic_type → internal · Testing → Filter name → Events retained · Active → Exclude → Permanent loss](./assets/internal-traffic.svg)

4. Save in **Testing**. After 24–36 hours use **Explore → Free form** with **Test data filter name** and **Event name** in Rows and **Event count** in Values.

5. Compare office and outside visits before switching to **Active**. **Inactive** stops future filtering. Excluded events cannot be recovered in reports or BigQuery.
