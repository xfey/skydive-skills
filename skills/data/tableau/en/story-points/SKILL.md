---
name: tableau-story-points
title: "Story point state and presentation controls"
description: "Save alternate view states as story points and present them with the navigator."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Story", "Update", "Presentation Mode"]
sources:
  - title: "Tableau · Create a Story"
    url: "https://help.tableau.com/current/pro/desktop/en-us/story_create.htm"
  - title: "Tableau · The Story Workspace"
    url: "https://help.tableau.com/current/pro/desktop/en-us/story_workspace.htm"
  - title: "Tableau · Keyboard Shortcuts"
    url: "https://help.tableau.com/current/pro/desktop/en-us/shortcut.htm"
---

# Story point state and presentation controls

Story points can reuse a worksheet or dashboard while retaining different filters, sorts and annotations.

1. Click **New Story**. Set **Size** and drag a sheet onto the first point. Use **Add a caption** to label the point in the navigator.

2. After changing a filter or sort, click **Update** above the navigator to store the state in the current point. **Save as New** keeps the previous point and adds the modified state.

![Update · Save as New · Present](./assets/controls.svg)

3. Use **Duplicate** to branch from the current point or **Blank** for another view. Drag navigator items to change their sequence. Change the navigator style on **Layout**.

4. Toggle **Presentation Mode** with `⌥Return` (Windows `F7`). Use the navigator to step through the saved states and `Esc` to leave presentation.
