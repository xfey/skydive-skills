---
name: power-bi-dynamic-text
title: "Dynamic titles and smart narrative values"
description: "Bind a visual title and editable narrative text to filter-aware measures."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Dynamic titles", "Smart narrative", "SELECTEDVALUE"]
sources:
  - title: "Create expression-based titles and subtitles | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-conditional-format-visual-titles"
  - title: "Create smart narrative summaries | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-smart-narrative"
---

# Dynamic titles and smart narrative values

Titles label a visual's current scope. A custom narrative combines prose with live values.

1. Create a text measure such as `Caption = "Group · " & SELECTEDVALUE(Dim[Group], "Multiple or none")`. The fallback covers zero or multiple values.

2. Select a visual → **Format → General → Title**. Enable it and choose **fx** next to the title text. Select the text measure.

![One filter context, two text outputs](./assets/controls.svg)

3. For a page summary select the empty canvas → **Visualizations → Narrative → Custom**. Right-click one visual → **Summarize** for a narrower scope.

4. In the narrative editor place the cursor → **Value**. Pick a field or measure under **Data**, choose the aggregation, name it and save.

5. Set decimal places on the inserted value. Filter changes update bound values while typed commentary remains fixed.
