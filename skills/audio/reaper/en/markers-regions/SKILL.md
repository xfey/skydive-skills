---
name: reaper-markers-regions
title: "Markers, regions and moving contents"
description: "Name points and spans, then move a region with or without its arrangement."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Markers", "Regions", "Region/Marker Manager"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 179"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=179"
  - title: "REAPER Videos · 12. Markers & Regions"
    url: "https://www.reaper.fm/videos.php#rPUFHabfdI0"
---

# Markers, regions and moving contents

1. Press **M** at the cursor to drop a numbered marker or **⇧M** (**Shift+M**) to name it immediately. A marker represents one position.

2. Make a time selection and press **⇧R** (**Shift+R**) for `Markers: Insert region from time selection`. A region has two boundaries and appears as a bar above the ruler.

3. **⇧-double-click** (**Shift-double-click**) the region bar to edit its name and color. Drag either edge to change the span without rearranging the underlying items.

![Copy a region with its contents](./assets/diagram.svg)

4. Drag the region body to move the section with its media. **⌘-drag** (**Ctrl-drag**) it to copy the section, including intervening gaps.

5. **⌥-drag** (**Alt-drag**) moves only the region definition. **⌥⌘-drag** (**Ctrl+Alt-drag**) copies the definition over existing material.

6. Open `View > Region/Marker Manager` to filter names and edit positions. Region names feed the `$region` wildcard in `File > Render…`.
