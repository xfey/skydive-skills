---
name: gws-filter-unique-sort
title: "FILTER, UNIQUE and SORT pipelines"
description: "Build a sorted, distinct list that follows a condition and resizes as the source changes."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "FILTER", "UNIQUE", "SORT"]
sources:
  - title: "FILTER function"
    url: "https://support.google.com/docs/answer/3093197?hl=en"
  - title: "UNIQUE"
    url: "https://support.google.com/docs/answer/10522653?hl=en"
  - title: "SORT function"
    url: "https://support.google.com/docs/answer/3093150?hl=en"
---

# FILTER, UNIQUE and SORT pipelines

**Sheets → empty output cell → formula bar**

- With names in A and status in B, start with `=FILTER(A2:A100,B2:B100="Open",A2:A100<>"")`. Both tests must pass.

- Each condition must span the same rows as its input. For either status use `(B2:B100="Open")+(B2:B100="Hold")` as one condition.

- `UNIQUE` keeps the first occurrence of each distinct row. Pass only the name column if other columns should not distinguish duplicates.

![FILTER → B · A · B · UNIQUE → B · A · SORT ↑ → A · B](./assets/diagram.svg)

- `=SORT(UNIQUE(FILTER(A2:A100,B2:B100="Open",A2:A100<>"")),1,TRUE)` sorts the resulting first column ascending. `FALSE` reverses it.

- `FILTER` returns `#N/A` on no matches. Wrap the expression with `IFNA(…,"")` after checking the input dimensions.
