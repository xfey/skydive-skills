---
name: ga4-report-dates
title: "Date ranges and weekday-matched comparisons"
description: "Choose consecutive periods or match weekdays to avoid mistaking a weekend effect for a trend."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Report Tools", "Date picker (top right)", "Compare"]
sources:
  - title: "Change and compare date ranges in reports"
    url: "https://support.google.com/analytics/answer/13412290?hl=en"
---

# Date ranges and weekday-matched comparisons

**Reports → Open report → Date picker (top right) → Compare**

1. Choose a preset or click start and end dates on the calendar. **Realtime** uses a rolling window and has no date picker.

2. Turn on **Compare**. **Previous period** selects the immediately preceding interval of the same length. For Wednesday and Thursday it selects Monday and Tuesday.

3. **Previous period (match day of week)** aligns the starting weekday. The same two days now compare with the prior Wednesday and Thursday.

![Current range → Wed – Thu → 11 – 12 Jan 2023 · Previous period → Mon – Tue → 9 – 10 Jan · Match weekdays → Wed – Thu → 4 – 5 Jan](./assets/report-dates.svg)

4. For year-over-year analysis select **Previous year**, check both date ranges and click **Apply**. Check whether today’s partial data is being compared with a complete day.

5. Use the line chart menu to switch day, week or month aggregation. This changes the plotted intervals. Report customization cannot lock a report to fixed dates.
