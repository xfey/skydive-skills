---
name: fl-studio-arrangement-markers
title: "Arrangement clones and time markers"
description: "Compare alternate layouts, jump over regions and limit a meter change to a selection."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Arrangement", "Time markers", "Time signature"]
sources:
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
  - title: "Image-Line · Keyboard & Mouse Shortcuts"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/basics_shortcuts.htm"
---

# Arrangement clones and time markers

1. Open the Playlist (**F5**) and choose `Arrangement selector > Clone` to copy the layout. Switch arrangements in that selector. Both can refer to the same project patterns and audio channels.

2. Move or remove placements in the clone independently. Choose `Clip menu > Make unique` before changing a shared score for one arrangement.

3. Use `Time markers > Add marker` (**⌥T**, **Alt+T**), name it and drag it along the ruler. Right-click a marker for its playback action.

![Clone → Shared sources · Marker skip → Jump to next · Meter → 4/4 → 3/4 → 4/4](./assets/diagram.svg)

4. Loop returns here at the song end. Marker loop returns here at the next marker. Marker skip jumps forward to the next marker and leaves the underlying clips intact.

5. Select a ruler range and choose `Add time signature change` (**⇧⌥T**, **Alt+Shift+T**). A second marker restores the previous meter at the selection end.
