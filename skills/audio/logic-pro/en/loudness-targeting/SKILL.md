---
name: logic-pro-loudness-targeting
title: "Loudness Meter and true-peak limiting"
description: "Measure integrated LUFS over a whole program and estimate the gain change under a true-peak constraint."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Loudness Meter", "LUFS", "True Peak", "Limiter"]
sources:
  - title: "Apple · Logic Pro · Loudness Meter"
    url: "https://support.apple.com/guide/logicpro/loudness-meter-lgce12d9d256/mac"
  - title: "Apple · Logic Pro · Limiter controls"
    url: "https://support.apple.com/guide/logicpro/limiter-controls-lgcef1becd08/mac"
  - title: "Apple · Logic Pro · Level Meter"
    url: "https://support.apple.com/guide/logicpro/level-meter-lgcef24f3e79/mac"
---

# Loudness Meter and true-peak limiting

Integrated loudness describes a measured interval. A peak ceiling limits brief excursions and cannot set integrated loudness by itself.

1. On Stereo Out place `Dynamics > Limiter` before `Metering > Loudness Meter` in Audio FX. Set the output fader to unity so it adds no gain after the meters.

2. Use Limiter’s `Precision` mode with `True Peak Detection`. Set Output Level for the delivery ceiling. Add `Metering > Level Meter` in true-peak mode to measure peaks after limiting.

3. Drag the target line in Loudness Meter. Click `Reset`, start measurement with `Start/Pause` and play the full range once. Read M over 400 ms, S over 3 seconds and I over the run.

![Example delivery constraints](./assets/diagram.svg)

4. For a target of −14 LUFS-I and a reading of −17, estimate +3 dB before limiting. A measured −2 dBTP peak has only 1 dB of gain available under a −1 dBTP ceiling.

5. After changing gain, reset and measure again. Limiting and loudness gating can change the resulting LUFS. Use the delivery specification for both targets.
