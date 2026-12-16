---
name: logic-pro-phase-locked-editing
title: "Phase-locked multitrack quantization"
description: "Choose timing references and move related microphone tracks together during Flex edits."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Quantize-Locked", "Q-Reference", "Groups", "Flex Time"]
sources:
  - title: "Apple · Logic Pro · Quantize Flex Time activated tracks"
    url: "https://support.apple.com/guide/logicpro/quantize-flex-time-activated-tracks-lgcp7e16b361/mac"
  - title: "Apple · Logic Pro · Group Settings window"
    url: "https://support.apple.com/guide/logicpro/group-settings-window-lgcp8e9b8705/mac"
  - title: "Why Logic Pro Rules · Editing multiple tracks with groups"
    url: "https://whylogicprorules.com/groups/"
---

# Phase-locked multitrack quantization

Different microphones hear the same hit at different times. A shared edit preserves these small arrival offsets.

1. Select the related tracks with matching region boundaries. Choose `Mix > Create Group` (**⌃⌘G**) and open Group Settings.

2. Enable `Editing (Selection)` for shared selections and comp edits. Add `Quantize-Locked (Audio)` for phase-locked audio quantization.

3. Click `Show/Hide Flex` in Tracks and enable the same Flex Time mode throughout the group. Slicing works for distinct drum transients.

![One timing move across microphones](./assets/diagram.svg)

4. Activate `Q-Reference` only on tracks with clear attacks, such as close kick and snare. Leave distant microphones in the group with Q-Reference off.

5. Choose `Quantize` in one grouped Region inspector. The references supply positions for the entire group. Reduce `Q-Strength` to move the group partway toward the grid.
