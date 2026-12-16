---
name: notion-formula-dates
title: "Date arithmetic, range endpoints and formatted output"
description: "Date functions return different types. Choose a date for scheduling, a number for elapsed time or text for a label."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Formulas 2.0", "dateAdd()", "dateBetween()", "formatDate()"]
sources:
  - title: "Intro to formulas"
    url: "https://www.notion.com/help/formulas"
  - title: "Formula syntax & functions"
    url: "https://www.notion.com/help/formula-syntax"
  - title: "Database properties"
    url: "https://www.notion.com/help/database-properties"
---

# Date arithmetic, range endpoints and formatted output

Date functions return different types. Choose a date for scheduling, a number for elapsed time or text for a label.

1. In `Edit formula` use a date property `Span` with `End date` enabled. Read its endpoints with `dateStart(prop("Span"))` and `dateEnd(prop("Span"))`.

2. `dateAdd(dateEnd(prop("Span")), 7, "days")` returns a date one week after the end. Use `"months"` for calendar months.

3. `dateBetween(dateEnd(prop("Span")), dateStart(prop("Span")), "days")` measures end minus start. Reverse the arguments to reverse the sign.

![dateAdd() — Date · dateBetween() — Whole days · formatDate() — YYYY-MM-DD](./assets/diagram.svg)

4. A same-day span gives zero whole days. Use `"hours"` for shorter intervals or add one for an inclusive count of date-only days.

5. For an optional label use `if(empty(prop("Span")), "", formatDate(dateStart(prop("Span")), "YYYY-MM-DD"))`. The result is text.
