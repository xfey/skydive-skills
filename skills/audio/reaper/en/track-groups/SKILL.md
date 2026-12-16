---
name: reaper-track-groups
title: "Track groups and VCA Lead/Follow"
description: "Link controls or apply an automated gain offset while retaining individual fader settings."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["VCA Lead", "VCA Follow", "Track Grouping Matrix"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 107"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=107"
  - title: "REAPER Videos · VCAs or VCA Lead & Follow Tracks"
    url: "https://www.reaper.fm/videos.php#G-aZE97PD4w"
---

# Track groups and VCA Lead/Follow

1. Open `View > Track Grouping Matrix` **⌥⌘G** (**Ctrl+Alt+G**). Right-click a track name to edit its assignments. Select the same numbered group for all members.

2. For linked controls set `Volume Lead` on the driver and `Volume Follow` on the others. Enable both roles on each member for bidirectional adjustment.

3. Assign `Mute Lead`, `Pan Lead` or `Media/Razor Edit Lead` and their corresponding `Follow` roles separately. Grouping a fader alone leaves edits on other tracks independent.

![VCA gain in dB](./assets/diagram.svg)

4. For gain control without moving follower faders, use `VCA Lead` on a control track at 0 dB and `VCA Follow` on the mix tracks. No audio send is required.

5. Automate the lead’s volume. A −3 dB ride offsets each follower by −3 dB while its own volume envelope continues to play.

6. Enable `Flag: VCA follow is pre-FX` in the matrix (`VCA pre-FX follow` in the grouping dialog) if the offset should change the level entering its processors. This also changes compressor drive.
