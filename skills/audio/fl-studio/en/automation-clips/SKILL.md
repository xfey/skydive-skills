---
name: fl-studio-automation-clips
title: "Create Automation Clips and set bounds"
description: "Expose native or VST parameters and scale the clip’s output with Min and Max."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Automation Clip", "Last tweaked", "Min and Max"]
sources:
  - title: "Image-Line · Automation Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_automationclip.htm"
  - title: "Image-Line · Linking External Controllers"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/automation_linking.htm"
---

# Create Automation Clips and set bounds

1. In the Playlist (**F5**) first **⌘-drag** (**Ctrl+drag**) a time range on the ruler to define clip duration. Right-click a native knob > `Create automation clip`.

2. For a VST/AU parameter, move it and immediately choose `Tools > Last tweaked > Create automation clip`. Another adjustment can replace the last target.

3. If the plugin misses that gesture, open `Wrapper menu > Browse parameters`. Right-click the exposed parameter in the Browser and create its clip there.

![Timeline → Selected span · 0–100% → Full travel · 25–75% → Scaled output](./assets/diagram.svg)

4. Double-click the Automation Clip to open its editor. Min and Max map the envelope floor and ceiling to a smaller span of the target’s normalized range.

5. With Min 25% and Max 75%, a halfway point outputs 50%. A frequency knob with logarithmic scaling reaches its own midpoint in knob travel, which may differ from the arithmetic mean in Hz.
