---
name: fl-studio-limiter-sidechain
title: "Fruity Limiter sidechain compression"
description: "Select a detector input by name and set compression depth, knee and recovery time."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Fruity Limiter", "Sidechain compression", "Ducking"]
sources:
  - title: "Image-Line · Fruity Limiter - Effect Plugin"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Limiter.htm"
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
---

# Fruity Limiter sidechain compression

1. In the Mixer (**F9**) select the trigger track. Right-click the routing arrow on the track to be attenuated > `Sidechain to this track`. Keep the send knob at zero.

2. Insert Fruity Limiter on the receiving track and click COMP. Right-click SIDECHAIN and choose the trigger by name. The number indexes incoming links, independent of Mixer track number.

3. With a single external source select 1. Zero uses the main input. Lower THRES until trigger peaks cross it and increase RATIO above 1:1 to reduce the receiver’s gain.

![Trigger → External peaks · Gain → Duck and recover · Soft knee → Gradual ratio](./assets/diagram.svg)

4. At 4:1 with a hard knee, 8 dB above threshold calls for 6 dB reduction once settled. Soften KNEE for a gradual transition around the threshold.

5. Shorten ATT for a faster dip and lengthen REL for slower recovery. Read the gain reduction trace as the trigger stops. A long release can bridge adjacent peaks.
