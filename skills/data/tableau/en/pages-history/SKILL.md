---
name: tableau-pages-history
title: "Pages shelf playback and mark history"
description: "Step through discrete states and retain previous marks or connecting trails during playback."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Pages", "Show History", "Trails"]
sources:
  - title: "Tableau · About the Marks Card"
    url: "https://help.tableau.com/current/pro/desktop/en-us/buildmanual_shelves.htm"
  - title: "Tableau · Keyboard Shortcuts"
    url: "https://help.tableau.com/current/pro/desktop/en-us/shortcut.htm"
  - title: "Tableau · Change the Type of Marks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_marktypes.htm"
---

# Pages shelf playback and mark history

Pages splits a view into successive frames while preserving a common plot layout.

1. Build a scatter plot. Select an ordered field and press `⌥⇧P` (Windows `Alt+Shift+P`) to put it on **Pages**. Each distinct page value gets a frame.

2. Use the page control to jump to a value or play forward or backward. Change playback speed without altering the date level on the shelf.

![Pages · History · Trails](./assets/controls.svg)

3. Enable **Show History**. Use **Length** for the number of previous pages and **Show** for marks, trails or both. Restrict history to selected marks to isolate a path.

4. For trails explicitly choose **Circle** or **Shape**. Keep one mark per color per page. Multiple marks of one color on a page prevent a unique trail.
