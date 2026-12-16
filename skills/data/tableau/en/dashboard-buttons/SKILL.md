---
name: tableau-dashboard-buttons
title: "Show/Hide buttons and navigation objects"
description: "Toggle a whole container or navigate without selecting a data mark."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Show/Hide", "Navigation", "Container"]
sources:
  - title: "Tableau · Create a Dashboard"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dashboards_create.htm"
  - title: "Tableau · Size and Lay Out Your Dashboard"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dashboards_organize_floatingandtiled.htm"
  - title: "Tableau · Use Dynamic Zone Visibility"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dynamic_zone_visibility.htm"
---

# Show/Hide buttons and navigation objects

A Show/Hide button targets a dashboard object. A Navigation button opens a different sheet, dashboard or story.

1. Place related controls inside one layout container. Select the container via **Layout → Item Hierarchy** and use **Add Show/Hide Button** on its menu.

2. Keep the button outside its target. Open **Edit Button**, confirm **Dashboard Item to Show/Hide** and set distinct appearances for shown and hidden states.

![Shown · Hidden · Navigation](./assets/controls.svg)

3. For navigation drag **Navigation** from **Objects**. In **Edit Button → Navigate to** choose the destination. Set text or image style and a tooltip.

4. While authoring use `⌥+Click` (Windows `Alt+Click`) to activate either button. Published viewers click normally. Hiding a floating container reveals the view underneath.
