---
name: fl-studio-step-loops
title: "Channel loops and swing mix"
description: "Repeat unequal sequences inside one pattern, commit looped steps and control swing by channel."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Advanced looping", "Swing mix", "Burn to pattern"]
sources:
  - title: "Image-Line · Channel Rack & Step Sequencer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/channelrack.htm"
  - title: "Image-Line · Miscellaneous channel settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_misc.htm"
---

# Channel loops and swing mix

1. In the Channel Rack (**F6**), right-click the loop control near the top left. `Loop step channels` repeats step rows at the next step boundary.

2. `Loop all channels` includes Piano Roll scores and rounds to a beat. The longest sequence supplies the space for shorter rows to repeat.

3. Enable `Advanced looping`. Right-click a row’s loop control to set its own loop point. A three-step period against four steps realigns every twelve steps.

![4 steps → Four cycles · 3 steps → Phase shifts · Swing → Delayed offbeats](./assets/diagram.svg)

4. Use `Burn to pattern` on the row to turn dim repetitions into editable events. Subsequent edits can now differ on each repeat.

5. Raise the rack Swing knob to delay alternate sixteenths. The spacing between the delayed step and the following straight step shrinks.

6. Select rows and use `Channel Rack menu > Set swing mix for selected`. At 0% they stay straight, at 100% they receive the full rack setting.
