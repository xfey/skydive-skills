---
name: reaper-takes
title: "Active takes and split-based comping"
description: "Switch performances independently on each split and retain alternatives in the same item."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Takes", "Crop", "Split", "Comp"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 161"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=161"
  - title: "REAPER Videos · Comping Takes"
    url: "https://www.reaper.fm/videos.php#9zyld5BicWQ"
---

# Active takes and split-based comping

1. In `Actions > Show action list…` (**?**, `Main`), run `Options: New recording splits existing items and adds takes (default)`. Record overlapping passes on a track without fixed lanes.

2. In `Options > Overlapping recording behavior` choose `Do not add lanes`. Enable `Options > Show all takes (when room)` with **⌘L** (**Ctrl+L**) and increase track height. These rows share one item boundary.

3. Click a take to make it active. With the item selected, **T** cycles forward and **⇧T** (**Shift+T**) backward even at compact height.

![Active take by split](./assets/diagram.svg)

4. Place the cursor at a transition and press **S**. All takes in that item split together. Select different takes on each side of the cut.

5. In `Item properties` (**F2**) leave `Play all takes` off for exclusive playback. Turning it on sums the takes and can raise the level.

6. `Take > Crop to active take` removes other choices from the selected items. To keep editing on separate rows, use `Take: Explode takes on selected tracks to fixed lanes` in `Main`.
