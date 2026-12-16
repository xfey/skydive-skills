---
name: logic-pro-step-sequencer
title: "Step Sequencer pattern length and subrows"
description: "Edit step values in parallel lanes and run independent row loops inside a pattern region."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Step Sequencer", "Pattern Region", "Subrows", "Chance"]
sources:
  - title: "Apple · Logic Pro · Pattern creation basics"
    url: "https://support.apple.com/guide/logicpro/pattern-creation-basics-lgcp29221958/mac"
  - title: "Apple · Logic Pro · Use edit modes"
    url: "https://support.apple.com/guide/logicpro/use-edit-modes-lgcpf8b9a06c/mac"
  - title: "Apple · Logic Pro · Edit rows"
    url: "https://support.apple.com/guide/logicpro/edit-rows-lgcpdccf3f37/mac"
---

# Step Sequencer pattern length and subrows

A row triggers one note or parameter. Its subrows expose different properties of those same steps.

1. Control-click empty space on a software instrument track and choose `Create Pattern Region`. Double-click the region to open Step Sequencer.

2. Set `Pattern Length` and the step rate. Sixteen steps at 1/16 fill one 4/4 bar. Click steps in `Step On/Off` mode to activate them.

3. Expand a row’s disclosure arrow. Use the subrow’s mode menu to show Velocity and Chance concurrently. Drag vertically to change values per step.

![Properties of one pattern row](./assets/diagram.svg)

4. `Note Repeat` subdivides one step into retriggers. `Gate` shortens the note within the step. In `Tie` mode drag the right edge across adjacent steps to sustain.

5. Set a shorter row loop in `Loop` mode. A three-step row against a four-step row at the same rate realigns every 12 steps during continuous playback.
