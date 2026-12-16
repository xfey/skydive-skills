---
name: logic-pro-smart-controls
title: "Smart Controls with multiple parameter mappings"
description: "Assign several plug-in parameters to one knob, scale their ranges and learn a hardware control."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Smart Controls", "Parameter Mapping", "Learn"]
sources:
  - title: "Apple · Logic Pro · Map screen controls"
    url: "https://support.apple.com/guide/logicpro/map-screen-controls-lgcp076273cd/mac"
  - title: "Apple · Logic Pro · Edit mapping parameters"
    url: "https://support.apple.com/guide/logicpro/edit-mapping-parameters-lgcpc1eebede/mac"
  - title: "Apple · Logic Pro · Assign hardware controls to screen controls"
    url: "https://support.apple.com/guide/logicpro/assign-hardware-controls-to-screen-controls-lgcp0155c51f/mac"
  - title: "Apple · Logic Pro · Global Commands"
    url: "https://support.apple.com/guide/logicpro/global-commands-lgcp02bf31b6/mac"
---

# Smart Controls with multiple parameter mappings

Parameter Mapping connects a screen control to sound parameters. External Assignment connects hardware to that screen control.

1. Select a track and choose `View > Show Smart Controls` (**B** in Logic Pro 11, **Y** in the Logic Pro 13 command table). Click its Inspector button. Select the onscreen knob or slider to assign.

2. Expand `Parameter Mapping`, click `Learn` and move the target control in a plug-in. Turn Learn off to end assignment.

3. Choose `Add Mapping` from the existing mapping’s pop-up menu. Pick another parameter. Moving the screen control now changes both.

![Opposed parameter ranges](./assets/diagram.svg)

4. Set `Range Min` and `Range Max` per mapping. Select `Invert Range` on one for opposing moves. Drag the three-dot handle to reorder mappings. The top mapping determines the displayed value.

5. Under `External Assignment` enable Learn, turn the physical knob and end learning. The hardware now drives all mappings on that screen control.
