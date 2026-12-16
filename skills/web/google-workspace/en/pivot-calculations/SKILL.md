---
name: gws-pivot-calculations
title: "Calculated fields and ratios of totals"
description: "Calculate a weighted rate inside a pivot using aggregated source fields."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Calculated field", "Pivot tables"]
sources:
  - title: "Create & use pivot tables"
    url: "https://support.google.com/docs/answer/1272900?hl=en"
---

# Calculated fields and ratios of totals

**Sheets → pivot table → Edit → Values → Add → Calculated field**

- Start with numeric fields `Amount` and `Units` in the source and a group under **Rows**. Use each source header exactly as written.

- Name the field and enter `=SUM(Amount)/SUM(Units)`. Use the **Columns** tab to insert fields and **Functions** for available functions.

- Set **Summarize by → Custom** for the aggregate expression and click **Add**. The calculation runs within each pivot group.

![Row / Amount / Units / Rate · 1 / 20 / 2 / 10 · 2 / 60 / 3 / 20 · Total / 80 / 5 / 16](./assets/diagram.svg)

- For (Amount, Units) pairs (20, 2) and (60, 3), the combined rate is 80 ÷ 5 = 16. Averaging the two row rates gives 15.

- Use `=IF(SUM(Units)=0,"",SUM(Amount)/SUM(Units))` to leave a zero-unit group blank.

- Quote field names with spaces, as in `=SUM('Net Amount')`. To diagnose unexpected results, add both source sums alongside the calculated field.
