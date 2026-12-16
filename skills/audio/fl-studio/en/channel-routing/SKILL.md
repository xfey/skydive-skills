---
name: fl-studio-channel-routing
title: "Channel selection and Mixer assignment"
description: "Send selected generators to free inserts, one destination or consecutive Mixer tracks."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Channel routing", "Mixer assignments", "Insert"]
sources:
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
  - title: "Image-Line · Channel Rack & Step Sequencer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/channelrack.htm"
  - title: "Image-Line · Mixer Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_mixermenu.htm"
---

# Channel selection and Mixer assignment

1. In the Channel Rack (**F6**), click a Channel selector beside its name to select just that channel. Right-click additional selectors or right-drag down the column to select several.

2. With the rack focused, `Assign selected to free mixer track(s)` (**⌘L**, **Ctrl+L**) finds available inserts. Clicking TRACK in Channel Settings assigns one channel.

3. For a specific destination, press **F9**, right-click its header and open `Channel routing`. The following shortcuts apply while the Mixer has focus.

![Rack focus → Free inserts · Mixer · ⌘L → One insert · Mixer · ⇧⌘L → Consecutive inserts](./assets/diagram.svg)

4. `Route selected channels to this track` (**⌘L**, **Ctrl+L**) sums them before the insert effects. The track fader then controls their combined level.

5. `Route selected channels starting from this track` (**⇧⌘L**, **Ctrl+Shift+L**) assigns separate inserts in rack order. Existing effects on those inserts still process audio.

6. Read the Mixer number left of each Channel button. Drag the number vertically to redirect an unlinked channel. Playlist row numbers have no bearing on that assignment.
