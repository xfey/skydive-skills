---
name: ga4-calculated-metrics
title: "Calculated metrics and formula fields"
description: "Build a reusable ratio from existing totals and choose its display unit."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Events & Fields", "Calculated metrics", "Create calculated metric", "Formula"]
sources:
  - title: "Create calculated metrics"
    url: "https://support.google.com/analytics/answer/14166471?hl=en"
---

# Calculated metrics and formula fields

**Admin → Data display → Custom definitions → Calculated metrics → Create calculated metric**

1. Enter **Name**. Check the generated **API name** before saving. This identifier cannot be edited later. Standard properties allow five calculated metrics, 360 properties allow 50.

2. In **Formula** start typing and select suggested metrics. Each metric token sits in braces, for example `{Shipping amount}/{Purchase revenue}`.

3. Use numbers, parentheses and `+ - * /` within 1,024 characters. Standard and custom metrics are valid operands. Nesting calculated metrics is unsupported.

![Shipping amount → 20 → Numerator · Purchase revenue → 400 → Denominator · Unit → 20 ÷ 400 → 0.05](./assets/calculated-metrics.svg)

4. Select the output **Unit of measurement** and **Save**. A unitless fraction of 0.05 represents 5%. Multiply by 100 only for a numeric percentage scale.

5. In **Explore → Free form** import the result and both inputs into Values. Compare totals for the same row and check for a zero denominator before interpreting a missing ratio.
