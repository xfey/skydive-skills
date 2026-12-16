---
name: power-bi-report-themes
title: "JSON report themes and visual overrides"
description: "Transfer palette and style defaults and restore inheritance for edited properties."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Report themes", "JSON", "dataColors", "visualStyles"]
sources:
  - title: "Use report themes in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-report-themes"
---

# JSON report themes and visual overrides

A theme supplies report-wide defaults. Explicit formatting can mask a theme change.

1. On the **Design** ribbon choose a theme from **Themes**. Use **Customize theme** to adjust colors, text and page defaults.

2. Use **Design → Download theme** to save a JSON starting point. Retain a distinct `name` when creating a variant.

![Series order in dataColors](./assets/controls.svg)

3. A minimal palette is `{"name":"Contrast","dataColors":["#43B9AD","#F2C811","#739EEB"]}`. Array order sets the sequence of default series colors.

4. Choose **Design → Import theme** and select the `.json` file. If validation fails, check property names, value types and the nesting of `visualStyles`.

5. For a manually colored visual, use **Reset to default** on the relevant format property to pick up the theme's value again.
