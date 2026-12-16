---
name: logic-pro-smart-tempo-hints
title: "Smart Tempo Editor hints and downbeat repair"
description: "Correct bar placement and ambiguous tempo detection using downbeat, beat and meter hints."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Smart Tempo Editor", "Hint Mode", "Downbeat"]
sources:
  - title: "Apple · Logic Pro · Improve the tempo analysis using hints"
    url: "https://support.apple.com/guide/logicpro/improve-the-tempo-analysis-using-hints-lgcpb99c36d7/mac"
  - title: "Apple · Logic Pro · Correct tempo analysis results using beat markers"
    url: "https://support.apple.com/guide/logicpro/correct-tempo-analysis-results-beat-markers-lgcp644481aa/mac"
---

# Smart Tempo Editor hints and downbeat repair

Hints guide a new analysis. Beat markers represent the resulting interpretation of the source file.

1. Select the audio region, press **E** and click `Smart Tempo`. Start Preview and enable the editor metronome with **M**.

2. Enable `Hint Mode`. Click the upper part of the waveform at consecutive bar starts to supply downbeats. Leave pickup notes before the first hint.

3. Click the lower part for intermediate beats when analysis halves or doubles the pulse. During Preview tap **D** for downbeats and **T** for beats.

![Timing hints on a waveform](./assets/diagram.svg)

4. Click the meter indicator above a downbeat hint to specify the time signature. Drag an inaccurate hint to the attack or double-click it to delete.

5. If `Edit > Apply Changes Automatically` is off, click the orange `Apply Changes` to recalculate. Turn Hint Mode off for direct beat marker editing. These edits describe the file’s timing independently of the LCD project tempo.
