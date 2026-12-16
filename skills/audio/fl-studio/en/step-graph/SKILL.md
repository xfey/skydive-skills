---
name: fl-studio-step-graph
title: "Step Sequencer and Graph Editor"
description: "Program step hits, change their note properties and offset timing within a step."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Step Sequencer", "Graph Editor", "Shift"]
sources:
  - title: "Image-Line · Channel Rack & Step Sequencer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/channelrack.htm"
  - title: "Image-Line · Keyboard & Mouse Shortcuts"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/basics_shortcuts.htm"
---

# Step Sequencer and Graph Editor

1. Open the Channel Rack (**F6**) and select a pattern. Left-click or drag across Step Sequencer cells to activate them. Right-drag to clear cells.

2. Right-click a Channel button for `Fill each 2 steps`, 4 or 8. Use `Advanced fill` to distribute a chosen number of hits over a cycle.

3. Select the row and open `Graph Editor` (**⌘K**, **Ctrl+K**). Drag over its bars to write values across steps. Velocity sets attack strength, Pan sets stereo position.

![Fill every 2 → Even triggers · Velocity → Accents · Shift → Delay two hits](./assets/diagram.svg)

4. Choose Note for semitone changes or Fine Pitch for smaller offsets. Per-note pan and fine pitch depend on instrument support.

5. Raise Shift to delay a hit by up to just under one sixteenth note. To anticipate a grid line, shift the preceding step forward.

6. Enable `Channel Rack menu > Mute removed steps` to preserve graph values when toggling hits off and back on.
