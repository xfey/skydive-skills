---
name: macos-shortcuts-date-arithmetic
title: "Adjust Date and Get Time Between Dates"
description: "Apply calendar offsets, measure intervals and convert Unix timestamps before formatting."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Adjust Date", "Get Time Between Dates", "Unix time"]
sources:
  - title: "Format Date timestamps · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/format-date-timestamps-apdfb33b0e17/7.0/mac/26"
  - title: "About date and time formatting · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/about-date-and-time-formatting-apd71b0ac246/7.0/mac/26"
  - title: "Custom date formats · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/custom-date-formats-apd8d9b19184/7.0/mac/26"
---

# Adjust Date and Get Time Between Dates

Apply calendar offsets, measure intervals and convert Unix timestamps before formatting.

1. Search for **Adjust Date**. Choose **Add** or **Subtract**, set the quantity and unit, then select a date token such as **Current Date**.

2. Use the start-of-day operation to remove time-of-day differences before comparing calendar dates. Adding a day can cross a daylight-saving change.

3. In **Get Time Between Dates** select the two date tokens and choose the output unit. For elapsed time use seconds or minutes.

![Date — 1970-01-01 UTC → Adjust Date — + 3600 s → Format Date — 01:00 UTC](./assets/diagram.svg)

4. For Unix seconds set **Date** to `1970-01-01 00:00:00 UTC` and add the timestamp in seconds. Divide a millisecond timestamp by 1000 first.

5. Apply **Format Date** last. The adjusted date remains usable in arithmetic, while the formatted result is text in the selected locale.
