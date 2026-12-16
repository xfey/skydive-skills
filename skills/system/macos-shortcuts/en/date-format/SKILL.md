---
name: macos-shortcuts-date-format
title: "Format Date with custom ICU patterns"
description: "Distinguish month and minute fields, calendar years and literal separators."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Format Date", "Custom", "Format String", "ICU"]
sources:
  - title: "Custom date formats · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/custom-date-formats-apd8d9b19184/7.0/mac/26"
  - title: "Date and time formats · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/date-and-time-formats-apdfbad418ca/7.0/mac/26"
  - title: "Technical standards · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/technical-standards-apdfd459e13d/7.0/mac/26"
---

# Format Date with custom ICU patterns

Distinguish month and minute fields, calendar years and literal separators.

1. Add **Format Date**, bind a date and expand the card. Set either **Date Format** or **Time Format** to **None** to omit that part.

2. Choose `Date Format > Custom` to reveal **Format String**. Shortcuts uses Unicode TR35 date patterns, also used by ICU.

3. Use `yyyy-MM-dd` for calendar year, month and day. Uppercase `YYYY` is a week-based year that can differ near New Year.

![Date Format — Custom → Format String — yyyy-MM-dd'T'HH:mm → Text — 2026-04-09T08:05](./assets/diagram.svg)

4. For 24-hour time use `HH:mm:ss`. Lowercase `mm` gives minutes. Use `hh:mm a` when a 12-hour clock needs a period marker.

5. Quote literal letters in `yyyy-MM-dd'T'HH:mm:ssXXX`. `XXX` encodes the offset. Quoting a literal Z never converts a local date to UTC.
