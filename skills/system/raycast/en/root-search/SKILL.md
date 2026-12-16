---
name: raycast-root-search
title: "Tune Root Search sources and Favorites"
description: "Separate which items can appear, how closely they must match and what shows before typing."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Root Search", "Favorites", "Search Scopes", "Reset Ranking"]
sources:
  - title: "Settings · Raycast Manual"
    url: "https://manual.raycast.com/settings"
  - title: "Search Bar · Raycast Manual"
    url: "https://manual.raycast.com/search-bar"
  - title: "Applications · Raycast Manual"
    url: "https://manual.raycast.com/applications"
---

# Tune Root Search sources and Favorites

Separate which items can appear, how closely they must match and what shows before typing.

1. Open **Settings → Launcher → Customize Search**. Toggle **Files** and **Contacts** independently to control inline matches.

2. Under **Root Search Sensitivity**, **High** keeps closer matches. **Low** widens the list when short queries miss results.

3. For missing apps, go to **Settings → Applications → Search Scopes**. Add a folder with **+** and enable **Deep Search** to include up to three nested levels.

![Customize Search → Files and Contacts · High → Fewer, closer matches · Add to Favorites → Visible before typing](./assets/diagram.svg)

4. Highlight a result and use `⌘K → Add to Favorites`. Clear the query to see the pinned row above other results.

5. On a favorite use **Move Favorite Up** or **Move Favorite Down**. **Remove from Favorites** returns it to normal ranking.

6. To undo a learned preference for one command, open its Action Panel and choose **Reset Ranking**.
