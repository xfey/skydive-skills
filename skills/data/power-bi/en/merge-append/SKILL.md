---
name: power-bi-merge-append
title: "Merge join kinds, fuzzy keys and Append"
description: "Match rows by key or stack tables by column name."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Power Query", "Merge Queries", "Fuzzy matching", "Append Queries"]
sources:
  - title: "Merge queries overview | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/merge-queries-overview"
  - title: "Fuzzy merge | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/merge-queries-fuzzy-match"
  - title: "Append queries | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/append-queries"
  - title: "Shape and combine data in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-shape-and-combine-data"
---

# Merge join kinds, fuzzy keys and Append

Merge produces nested tables for matching records. Append adds rows without testing keys.

1. In Power Query Editor choose **Home → Merge Queries**. Select corresponding columns of like types in each preview. Hold `Ctrl` to select composite keys in the same order.

2. **Inner** keeps matches. **Left outer** or **Right outer** preserves its named side, **Full outer** preserves both. **Left anti** and **Right anti** isolate unmatched rows on one side.

![Keys retained after expansion](./assets/controls.svg)

3. Expand the result column to pick fields. Multiple right matches multiply left rows on expansion.

4. For text keys enable **Use fuzzy matching to perform the merge**. Raise the similarity threshold from 0.80 toward 1 for stricter matches. Limit matches to 1 for a single candidate.

5. Use **Home → Append Queries** for like-grained inputs. Missing columns get `null` and column order can differ.
