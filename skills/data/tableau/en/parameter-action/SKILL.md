---
name: tableau-parameter-action
title: "Parameter actions and multi-mark aggregation"
description: "Write one value from a selection into a parameter and define the result when marks are cleared."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Change Parameter", "Source Field", "Aggregation"]
sources:
  - title: "Tableau · Parameter Actions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/actions_parameters.htm"
  - title: "Tableau · Create Parameters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/parameters_create.htm"
  - title: "Tableau · Add Reference Lines, Bands, Distributions, and Boxes"
    url: "https://help.tableau.com/current/pro/desktop/en-us/reference_lines.htm"
---

# Parameter actions and multi-mark aggregation

A parameter action reduces the source marks to one scalar that every consumer of the parameter can use.

1. Create a typed target parameter and use it in a calculation or reference line. Put the source field on **Detail** if the mark does not already supply it.

2. Choose **Dashboard → Actions → Add Action → Change Parameter**. Pick the source sheet, **Target Parameter** and a compatible **Source Field**.

![Select · Average · Clear selection](./assets/controls.svg)

3. Run on **Hover**, **Select** or **Menu**. With **Aggregation → None**, different selected values prevent an update. For numeric multi-selection choose an aggregation such as Average.

4. For clearing choose **Keep current value** to latch the selection or **Set value to** for an explicit reset. A parameter control shows the resulting scalar.
