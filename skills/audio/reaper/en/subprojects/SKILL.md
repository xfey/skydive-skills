---
name: reaper-subprojects
title: "Subprojects and rendered audio proxies"
description: "Edit a nested RPP in its own tab and control the rendered range heard in the parent."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Subprojects", "RPP", "Proxy", "Project tabs"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 236"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=236"
  - title: "Cockos · REAPER User Guide 7.86 · p. 239"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=239"
---

# Subprojects and rendered audio proxies

1. In a saved parent project select a track, place the cursor and choose `Insert > New subproject`. A time selection sets the initial span. Save the nested `.RPP`.

2. To nest an existing project use `Insert > Media file…` and select its `.RPP`. The parent holds a media item linked to the subproject.

3. For selected tracks choose `Track > Move tracks to new subproject`. Include needed buses and folder parents. Connections crossing the new project boundary are removed.

![Nested project playback](./assets/diagram.svg)

4. Double-click the subproject item to edit it in a tab. Move the `=START` and `=END` markers to delimit the proxy, allowing room for effect tails.

5. Save with **⌘S** (**Ctrl+S**). By default REAPER renders a `.RPP-PROX` audio file for parent playback. Extend the parent item edge if the child grew longer.

6. Right-click a project tab for `Defer rendering of subprojects (render on tab switch rather than save)`. With this on, switch back to the parent to refresh the proxy.
