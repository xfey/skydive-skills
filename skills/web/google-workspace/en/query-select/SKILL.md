---
name: gws-query-select
title: "QUERY selection, conditions and sorting"
description: "Select columns in a new order, filter by type and label the output without rearranging the source."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "QUERY", "SELECT", "WHERE", "ORDER BY", "LABEL"]
sources:
  - title: "QUERY function"
    url: "https://support.google.com/docs/answer/3093343?hl=en"
---

# QUERY selection, conditions and sorting

**Sheets → empty cell outside A1:C100 → formula bar**

- Enter `=QUERY(A1:C100,"select B, A where C >= 10 order by C desc label B 'Item'",1)`. Here A is a date, B text and C numeric. If your locale requires semicolons, change only the argument separators outside the quoted query.

- The final `1` counts source header rows. Use `0` for no header. Omitting it or using `-1` lets Sheets guess.

- `select B, A` outputs two columns even though C controls filtering and ordering. Use column letters for a sheet range and `Col1`, `Col2` for an array input.

![B / C / C ≥ 10 / Rank · A / 8 / — / — · B / 12 / ✓ / 2 · C / 25 / ✓ / 1](./assets/diagram.svg)

- Inside the double-quoted query use `where B = 'Open'` for text or `where A >= date '2025-01-01'` for dates. Use `is not null` for populated cells.

- `order by C desc` puts larger values first. `label B 'Item'` only changes the displayed heading. A query string in E1 can replace the whole quoted argument.

- QUERY uses the SQL-like Google Visualization query language. The majority type in each column wins, so text mixed into a numeric column may appear as null.
