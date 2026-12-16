---
name: ga4-bigquery-export
title: "BigQuery daily and streaming exports"
description: "Choose a dataset location, stream coverage and delivery cadence for raw events."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Advertising & Links", "BigQuery links", "events_intraday", "Streaming"]
sources:
  - title: "Set up BigQuery Export"
    url: "https://support.google.com/analytics/answer/9823238?hl=en"
  - title: "BigQuery Export schema"
    url: "https://support.google.com/analytics/answer/7029846?hl=en"
---

# BigQuery daily and streaming exports

**Admin → Product links → BigQuery links → Link**

1. Use a GA4 Editor with the required Cloud project permissions, such as Owner. Enable the BigQuery API, click **Choose a BigQuery project**, pick the project and **Confirm**.

2. Check the dataset region before **Next**. Changing an existing export location can require relinking and leave a gap. **Configure data streams and events** selects streams and event exclusions.

3. **Daily** writes `events_YYYYMMDD`. Standard properties have a daily batch limit of one million events. Late arrivals can update previous daily tables for three days.

![GA4 property → Select streams → Exclude events · Daily → events_YYYYMMDD → Batch · Streaming → events_intraday_ → Provisional](./assets/bigquery-export.svg)

4. **Streaming** populates `events_intraday_YYYYMMDD` during the day and can incur extra charges. Both options can run together. Use the daily table once complete to avoid duplicates.

5. Review and **Submit**. Check `analytics_<property_id>` in BigQuery. Export starts going forward with no automatic historical backfill. The sandbox lacks streaming.
