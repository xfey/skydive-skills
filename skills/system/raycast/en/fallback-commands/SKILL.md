---
name: raycast-fallback-commands
title: "Route unmatched searches to fallback commands"
description: "Pass the original query to a search engine, a script or Quick AI without typing it twice."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Fallback Commands", "Manage Fallback Commands", "Add to Fallbacks"]
sources:
  - title: "Settings · Raycast Manual"
    url: "https://manual.raycast.com/settings"
  - title: "Fallback Commands · Raycast Manual v1"
    url: "https://manual.raycast.com/v1/fallback-commands"
  - title: "Script Commands · Raycast Manual"
    url: "https://manual.raycast.com/script-commands"
---

# Route unmatched searches to fallback commands

Pass the original query to a search engine, a script or Quick AI without typing it twice.

1. Open **Settings → Launcher → Fallback Commands** in v2. In Raycast v1, run **Manage Fallback Commands**.

2. Select an eligible search command in Root Search and choose `⌘K → Add to Fallbacks`. The action appears only for supported commands.

3. Drag the handles in Settings to put the preferred destination first. **Move Up in Fallbacks** and **Move Down in Fallbacks** also change the order.

![No match → Keep the query · Move Up in Fallbacks → Change first choice · ↩ → Send to selected command](./assets/diagram.svg)

4. Type a phrase with no ordinary matches. Check which fallback is selected before pressing `↩`, especially when **Quick AI** is first.

5. For a **Script Command**, make the first argument text and all remaining arguments optional. Raycast supplies the query as argument one.

6. Choose **Remove from Fallbacks** to stop offering the command here. Its normal search entry remains available.
