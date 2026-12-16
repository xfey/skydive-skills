---
name: logic-pro-beat-mapping
title: "Beat Mapping from MIDI notes and audio transients"
description: "Anchor ruler positions to a free performance and generate tempo events without quantizing the reference."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Beat Mapping", "Analyze Transients", "Tempo"]
sources:
  - title: "Apple · Logic Pro · On MIDI regions"
    url: "https://support.apple.com/guide/logicpro/on-midi-regions-lgcp46a73246/mac"
  - title: "Apple · Logic Pro · On audio regions"
    url: "https://support.apple.com/guide/logicpro/on-audio-regions-lgcp6338b8d1/mac"
  - title: "Apple · Logic Pro · Automatic beat mapping"
    url: "https://support.apple.com/guide/logicpro/automatic-beat-mapping-lgcp85d272f0/mac"
  - title: "Midifan · 将自由录制的 MIDI 对齐到小节与节拍"
    url: "https://www.midifan.com/modulearticle-detailview-7910.htm"
---

# Beat Mapping from MIDI notes and audio transients

Beat Mapping adjusts the spacing of musical beats over elapsed time. A sparse reference makes the intended pulse easier to identify.

1. Press **G**, Control-click the global track headers and enable `Beat Mapping`. Show `Tempo` alongside it.

2. Select the MIDI region. For dense playing, copy only downbeat notes onto a temporary MIDI track and select that region as the reference.

3. For audio choose `Beat Mapping > Analyze Transients` from the lane title. Use **−/+** to thin out or reveal blue transient lines.

![Connecting the ruler to attacks](./assets/diagram.svg)

4. Click a beat on the upper ruler. Drag the bottom of its line to the corresponding onset below. Work left to right as Logic inserts tempo events.

5. With a regular reference, open the lane title’s `Beats from Region` command. Set the note value to match the reference pulse, such as a quarter for one event per quarter note.
