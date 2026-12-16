---
name: logic-pro-mastering-assistant
title: "Mastering Assistant analysis and level matching"
description: "Control the analysis range, scale automatic EQ and compare mastering changes at compensated loudness."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Mastering Assistant", "Auto EQ", "Loudness Compensation"]
sources:
  - title: "Apple · Logic Pro · Add Mastering Assistant to a project"
    url: "https://support.apple.com/guide/logicpro/add-mastering-assistant-to-a-project-lgcpcdadb295/mac"
  - title: "Apple · Logic Pro · Mastering Assistant parameters"
    url: "https://support.apple.com/guide/logicpro/mastering-assistant-parameters-lgcpa4b810ba/mac"
---

# Mastering Assistant analysis and level matching

Mastering Assistant analyzes the stereo output. An active cycle restricts its analysis to that section.

1. Press **X** and click the `Mastering Assistant` slot on Stereo Out. If hidden, enable its button in `Logic Pro > Settings > View > Mixer`.

2. Turn Cycle off for the whole project. After balance changes click `Reanalyze`. A cycle changes this to `Reanalyze Section`.

3. Choose `Character` first. Clean is the baseline. Additional characters require Apple silicon. Scale the learned correction with `Auto EQ` and shape broad changes with `Custom EQ`.

![Analysis scope](./assets/diagram.svg)

4. Adjust `Loudness` while reading integrated LUFS and True Peak. The center position typically approaches −14 LUFS-I, with the actual value dependent on the mix. Monitor correlation while widening.

5. Enable `Loudness Compensation` for a matched comparison with `Bypass`. Disable compensation and bypass before measuring or bouncing the processed master.
