---
name: power-bi-button-navigation
title: "Page navigators and conditional button destinations"
description: "Choose automatic page links, bookmark groups or a destination driven by a measure."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Page navigation", "Bookmark navigator", "Button action"]
sources:
  - title: "Create page and bookmark navigators | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/button-navigators"
  - title: "Create and configure buttons in Power BI reports | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-buttons"
---

# Page navigators and conditional button destinations

A navigator maintains a set of links. A standalone button targets one action at a time.

1. Use **Insert → Buttons → Navigator → Page navigator**. Labels and order track report tabs as pages are renamed or reordered.

2. In the navigator format settings choose which pages to include. Adjust grid orientation and give the selected state a distinct fill.

![Navigation target resolution](./assets/controls.svg)

3. Use **Bookmark navigator** for a group of captured states. Limiting it to one group keeps unrelated reset actions out of the strip.

4. For one button choose **Insert → Buttons → Blank → Action → Page navigation**. Set **Destination** or use **fx** with a text measure returning the exact page name.

5. For a disconnected page list, `SELECTEDVALUE(Pages[Name], "Index")` supplies a fallback if the Index page exists. Use `Ctrl`-click while editing.
