---
name: raycast-unit-currency
title: "Convert units, currencies and percentages"
description: "Enter natural-language expressions in Root Search and choose formatted or numeric output."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Calculator", "Currency", "Units", "Percentages"]
sources:
  - title: "Calculator · Raycast Manual"
    url: "https://manual.raycast.com/calculator"
  - title: "Search Bar · Raycast Manual"
    url: "https://manual.raycast.com/search-bar"
---

# Convert units, currencies and percentages

Enter natural-language expressions in Root Search and choose formatted or numeric output.

1. In **Root Search**, type `10ft in m`. **Calculator** shows the expression on the left and the result on the right as you type.

2. Use `2 inches in px at 72 ppi` to specify density. The same length at twice the density gives twice the pixel count.

3. Try `100 USD in GBP`. If rates look stale, select the result and run `⌘K → Refresh Currencies`.

![10ft in m → 3.048 meters · 2 inches in px at 72 ppi → 144 pixels · 20% of 500 → 100 before formatting](./assets/diagram.svg)

4. `20% of 500` gives the portion, 100. `20% discount off $500` gives the remaining price, $400.

5. Press `↩` to copy the displayed answer, `⌘↩` to paste it into the active app or `⌥⌘C` to copy the unformatted value.

6. Choose **Put Answer in Search Bar** to continue calculating. `⌥⇧⌘C` copies both the question and answer.
