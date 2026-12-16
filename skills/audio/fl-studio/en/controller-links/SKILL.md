---
name: fl-studio-controller-links
title: "Controller links and inverse mappings"
description: "Learn a MIDI CC, share one internal controller and invert a second destination."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Link to controller", "MIDI CC", "Mapping formula", "Remove conflicts"]
sources:
  - title: "Image-Line · Linking External Controllers"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/automation_linking.htm"
  - title: "Image-Line · Automation Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_automationclip.htm"
---

# Controller links and inverse mappings

1. Right-click a knob > `Link to controller`. For third-party controls use `Tools > Last tweaked > Link to controller`. Enable Auto detect and move a MIDI CC to learn its port, channel and number.

2. Remove conflicts replaces existing assignments when reusing a source. Clear it before linking the same CC to more destinations. Increase Smoothing time to soften abrupt hardware steps.

3. For software modulation choose an Automation Clip or plugin output from Internal controller. Use Mapping formula `Input` for direct tracking, then Accept.

![Controller → Two targets · Input → 0 → 1 · 1-Input → 1 → 0](./assets/diagram.svg)

4. Link another knob to the same source with `1-Input`. At 20% input the second control receives 80%. These are complementary control positions, independent of each knob’s value scale.

5. For several clip destinations open the Automation Clip editor > Target links, click +, move the targets, then click + again. Use Edit on an individual link for its mapping.
