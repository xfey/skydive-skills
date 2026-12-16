---
name: final-cut-pro-speed-ramps
title: "Blade Speed segments and speed ramps"
description: "Build a variable-speed clip with independently adjustable transitions."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Blade Speed", "Speed Transitions", "Retime Editor"]
sources:
  - title: "Apple · Create variable speed effects"
    url: "https://support.apple.com/guide/final-cut-pro/create-variable-speed-effects-ver95783cbbc/mac"
  - title: "Apple · Add speed transitions"
    url: "https://support.apple.com/guide/final-cut-pro/add-speed-transitions-ver41a2cd3ae/mac"
  - title: "Apple · Reset speed changes"
    url: "https://support.apple.com/guide/final-cut-pro/reset-speed-changes-ver15f864aa/mac"
---

# Blade Speed segments and speed ramps

Speed boundaries divide a retime bar without splitting the timeline clip.

1. Select a clip and press **⌘R**. Position the skimmer at each boundary and use **⇧B** (Blade Speed) to create three segments.

2. Open the center segment’s rate menu and choose 50%. Leave the outside sections at 100%. Drag a segment handle to refine the rate.

![Speed over project time · Decelerate / Accelerate / Time](./assets/diagram.svg)

3. Enable `Retime > Speed Transitions`. Drag the edges of a shaded transition bar apart for a longer acceleration or deceleration.

4. Double-click the last frame of the outgoing speed segment. Clear `Speed Transition` for a hard change at this boundary alone.

5. Forward and reverse segments cannot share a speed transition. Use a hold between directions or leave the reversal abrupt.
