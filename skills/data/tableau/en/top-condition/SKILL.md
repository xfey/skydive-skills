---
name: tableau-top-condition
title: "Wildcard, condition and parameterized Top N filters"
description: "Match text, test aggregates and vary the number of ranked dimension members with a parameter."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Top N", "Wildcard", "Condition", "Context"]
sources:
  - title: "Tableau · Filter Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/filtering.htm"
  - title: "Tableau · Create Sets for Top N and Others"
    url: "https://help.tableau.com/current/pro/desktop/en-us/sortgroup_sets_topn.htm"
  - title: "Tableau · Improve Performance with Context Filters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/filtering_context.htm"
  - title: "Tableau · Create Parameters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/parameters_create.htm"
---

# Wildcard, condition and parameterized Top N filters

A dimension filter chooses members. Its tabs combine constraints, so a static selection can exclude a newly qualifying member.

1. Drag a string dimension to **Filters**. Use **General** for an explicit list or **Wildcard** for a changing list matched by prefix, suffix or contained text.

2. On **Condition** set an aggregate threshold by field or enter a Boolean formula such as `COUNTD([Key]) >= 2` to test each member.

![Wildcard · Condition · Top N](./assets/controls.svg)

3. On **Top** choose **By field**, select Top or Bottom, then a measure and aggregation. Replace the count with an integer parameter `[N]` whose minimum is 1.

4. Choose **Show Parameter**. To rank within a selection, use **Add to Context** on the separate scope filter. Sort the dimension by the ranking measure to control display order.
