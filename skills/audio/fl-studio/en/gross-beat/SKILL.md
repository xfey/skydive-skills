---
name: fl-studio-gross-beat
title: "Gross Beat time slots and volume gates"
description: "Read the time buffer, smooth stepped gates and automate synchronized slot selection."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Gross Beat", "Time slots", "Volume gating"]
sources:
  - title: "Image-Line · Gross Beat"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Gross%20Beat.htm"
  - title: "Image-Line · Automation Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_automationclip.htm"
---

# Gross Beat time slots and volume gates

1. Load Gross Beat in the Mixer (**F9**). Select a green Time slot and an orange Volume slot independently. Each bank holds 36 editable envelopes.

2. The Time map spans four beats across and eight beats of history vertically. Horizontal segments play at normal speed. A vertical drop jumps back into the buffer.

3. Right-click to add envelope points. On the Volume side alternate full and zero levels with Hold segments for gating. Raise ATT and REL slightly to soften clicks.

![Time map → Repeat offsets · Volume gate → Open / closed · Slot control → Hold segments](./assets/diagram.svg)

4. Right-click the slot bank > `Create automation clip`. Copy the desired slot value into a Playlist point and choose Hold for the incoming transition to avoid passing through intermediate slots.

5. Trig Sync sets when a requested slot starts relative to the beat or bar. Pos Sync sets where playback enters its envelope. Use the internal Time mix to scale the effect.
