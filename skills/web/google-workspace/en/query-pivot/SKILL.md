---
name: gws-query-pivot
title: "QUERY grouping, totals and pivot columns"
description: "Aggregate repeated keys and turn distinct category values into columns with GROUP BY and PIVOT."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "QUERY", "GROUP BY", "PIVOT"]
sources:
  - title: "QUERY function"
    url: "https://support.google.com/docs/answer/3093343?hl=en"
---

# QUERY grouping, totals and pivot columns

**Sheets → formula bar → QUERY(data, query, headers)**

- Use A for the row key, B for category and C for amount, with headings in row 1. Enter formulas outside the input range.

- `=QUERY(A1:C100,"select A, sum(C) where A is not null group by A order by sum(C) desc label sum(C) 'Total'",1)` returns one row per key.

- Every selected column outside an aggregate must appear in `group by`. To keep separate rows per category, select A and B and group by both.

![X · Q1 → 4 + 6 → 10 · X · Q2 → 3 → 3 · Group total → 10 + 3 → 13](./assets/diagram.svg)

- `=QUERY(A1:C100,"select A, sum(C) where A is not null group by A pivot B",1)` creates one result column for each distinct B.

- For rows `(X,Q1,4)`, `(X,Q1,6)` and `(X,Q2,3)`, the X row shows 10 under Q1 and 3 under Q2. Missing combinations may be blank.

- Keep `where` before `group by` and `pivot` after it. Leave space to the right for new categories. A pivoted aggregate cannot also be the sort key.
