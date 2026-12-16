---
name: reaper-track-edit-groups
title: "Track edit groups and matching item boundaries"
description: "Propagate razor areas across linked tracks and limit which items follow an edge edit."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Media/Razor Edit", "Track Group Manager", "Grouping"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 129"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=129"
  - title: "REAPER Videos · Track Edit Grouping"
    url: "https://www.reaper.fm/videos.php#nu_eQydFCLg"
  - title: "Cockos · REAPER User Guide 7.86 · p. 130"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=130"
---

# Track edit groups and matching item boundaries

1. Select the tracks, press **?** in `Main` and run `Track: Create new track media/razor editing group for selected tracks`. The grouping follows tracks as their media changes.

2. Right-click the grouping toolbar button and enable `Enable item and track media/razor edit grouping`. **⇧⌥G** (**Shift+Alt+G**) toggles this switch without deleting assignments.

3. Open `View > Track Grouping Matrix`. Right-click a track name and set `Media/Razor Edit Lead` on the driver and `Media/Razor Edit Follow` on linked tracks. Select both roles for reciprocal edits.

![Shared razor edit across tracks](./assets/diagram.svg)

4. **⌥-right-drag** (**Alt-right-drag**) over a lead track to draw matching razor areas on the followers. Drag within the selection to move the linked ranges together.

5. For item edits, right-click the grouping button and choose whether both edges must match, either edge can match or enclosed items also follow. The strictest setting excludes staggered items.

6. Mouse edits can affect unselected followers. For actions that operate on selected items, include all intended items explicitly. Manage enabled groups under `View > Track Group Manager`.
