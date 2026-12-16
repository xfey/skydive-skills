---
name: power-bi-incremental-refresh
title: "Incremental refresh windows and partition boundaries"
description: "Bind RangeStart and RangeEnd, then separate retained history from the refresh interval."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Incremental refresh", "RangeStart", "RangeEnd", "Partitions"]
sources:
  - title: "Configure incremental refresh and real-time data | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/connect-data/incremental-refresh-configure"
  - title: "Query folding examples | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/query-folding-examples"
  - title: "Using parameters | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/power-query-query-parameters"
---

# Incremental refresh windows and partition boundaries

Desktop loads a sample interval. The service supplies partition-specific bounds when it applies the policy.

1. In Power Query Editor open **Home → Manage Parameters**. Create `RangeStart` and `RangeEnd` exactly as written, both **Date/Time**, with a short sample interval.

2. Filter the timestamp with `[Stamp] >= RangeStart and [Stamp] < RangeEnd`. Including only one endpoint prevents adjacent partitions from duplicating boundary rows.

![Adjacent partitions](./assets/controls.svg)

3. Check **View Native Query** where supported for both predicates. Choose **Close & Apply**, then in **Table view** right-click the table → **Incremental refresh**.

4. Enable the policy. Retain, for example, three years and refresh the latest seven days. **Detect data changes** uses a separate modification timestamp and cannot detect hard deletes.

5. Publish and refresh the semantic model in the service. The first refresh loads retained history. Later refreshes normally process only the recent window.
