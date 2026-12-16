---
name: logic-pro-midi-controller-events
title: "MIDI controller lanes and Event List values"
description: "Edit continuous controller data graphically and isolate individual pedal or modulation events by number."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["MIDI CC", "Event List", "Sustain", "Modulation"]
sources:
  - title: "Apple · Logic Pro · Automation/MIDI area in the Piano Roll Editor"
    url: "https://support.apple.com/guide/logicpro/automationmidi-area-in-the-piano-roll-editor-lgcpa90a61bf/mac"
  - title: "Apple · Logic Pro · Control change events"
    url: "https://support.apple.com/guide/logicpro/control-change-events-lgcp2158ecea/mac"
  - title: "Apple · Logic Pro · Filter event types"
    url: "https://support.apple.com/guide/logicpro/filter-event-types-lgcp21590343/mac"
---

# MIDI controller lanes and Event List values

A MIDI control change has a channel, a controller number and a value. The same data appears as a lane or as individual events.

1. Select a MIDI region, press **P** and click Show/Hide Automation in the Piano Roll. Set the automation button to `Region` for controller events that follow the notes.

2. Open the Automation/MIDI parameter menu. Choose modulation (CC 1) for a continuous curve or sustain (CC 64) for pedal changes. Cycle Through steps between populated lanes.

3. Draw or move points in the lane. For a conventional on/off sustain pedal, use 127 for down and 0 for up. A missing release can leave notes ringing beyond the region.

![Sustain and modulation events](./assets/diagram.svg)

4. Choose `Window > Open Event List` (**⌘7**). With the region’s events displayed use the event-type buttons to hide notes and leave Control changes visible.

5. Edit `Position` for time, `Ch` for channel 1–16, `Num` for the controller and `Val` for its 0–127 value. Changing Num redirects the message to a different control.
