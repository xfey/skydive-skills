---
name: power-bi-bookmark-visibility
title: "Bookmarks and Selection pane visibility toggles"
description: "Toggle layers with buttons while preserving the reader's slicer choices."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Bookmarks", "Selection pane", "Selected visuals", "Buttons"]
sources:
  - title: "Create report bookmarks in Power BI to share insights and build stories | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-bookmarks"
  - title: "Create and configure buttons in Power BI reports | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-buttons"
  - title: "Keyboard shortcuts in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-keyboard-shortcuts"
---

# Bookmarks and Selection pane visibility toggles

A bookmark captures chosen properties of all or selected visuals. Visibility and data state can be recalled separately.

1. Open **View → Bookmarks** and **View → Selection**. Rename the two layers and use the eye icons to show one and hide the other.

2. Select both layers with `Ctrl` in Selection. In **Bookmarks** choose **Add**, name the state and open **… → Selected visuals**.

![Bookmark capture settings](./assets/controls.svg)

3. Keep **Display** on, clear **Data** to preserve slicers and clear **Current page** to suppress navigation. Choose **Update** with both layers selected.

4. Reverse visibility and add a second bookmark with the same scope. **All visuals** would include unrelated objects. Hidden slicers still filter.

5. Use **Insert → Buttons → Blank**. Enable **Action**, set the type to **Bookmark** and assign the opposite state to each toggle. `Ctrl`-click in Desktop.
