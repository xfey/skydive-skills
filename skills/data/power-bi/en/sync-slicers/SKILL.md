---
name: power-bi-sync-slicers
title: "Sync slicers and page visibility"
description: "Share a selection across pages independently of where the control is shown."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Sync slicers", "Visibility", "Page filters"]
sources:
  - title: "Slicers overview in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-slicers"
---

# Sync slicers and page visibility

Sync carries filter state. Visible controls the presence of the slicer on each page.

1. Select a slicer on the source page and open **View → Sync slicers**. The pane lists pages for that selection.

2. Check **Sync** for the source and every page that should share its selection. Changes made on any synchronized page propagate to the others.

![Shared selection across pages](./assets/controls.svg)

3. Check **Visible** to show the control. Leave it clear with Sync on for a filtered page without a visible slicer.

4. Turn off Sync for an independent page. If it still has a local slicer, clear its existing selection separately.

5. For separate slicers in a named group, choose whether to sync field changes, filter changes or both. Position and size remain page-specific.
