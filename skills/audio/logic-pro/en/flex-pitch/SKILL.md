---
name: logic-pro-flex-pitch
title: "Flex Pitch note handles and MIDI extraction"
description: "Reshape pitch drift, tuning, vibrato, gain and formants, then derive editable MIDI notes."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Flex Pitch", "Fine Pitch", "Vibrato", "Formant Shift"]
sources:
  - title: "Apple · Logic Pro · Edit pitch and timing with Flex Pitch"
    url: "https://support.apple.com/guide/logicpro/edit-pitch-and-timing-with-flex-pitch-lgcpc53e6bef/mac"
  - title: "Apple · Logic Pro · Create MIDI from audio recordings"
    url: "https://support.apple.com/guide/logicpro/create-midi-from-audio-recordings-lgcpe2fd1b83/mac"
---

# Flex Pitch note handles and MIDI extraction

Flex Pitch exposes individual notes in monophonic audio. The small pitch trace shows variation inside each note.

1. Select the audio region, press **E** and enable Flex in the Audio Track Editor. Choose `Flex Pitch` in the Flex Mode menu.

2. Drag a note vertically for semitones, horizontally for timing or by either edge for length. Split a wrongly joined note with Scissors.

3. Hover over the note. Drag the upper corners vertically to reshape pitch drift at entry and exit. The lower corners adjust gain on the left and formant shift on the right.

![Six handles on a detected note](./assets/diagram.svg)

4. Drag `Fine Pitch` for cents and `Vibrato` for modulation depth. Apple’s current guide places Vibrato at top center and Fine Pitch below. Follow the hover labels if reversed.

5. Choose `Edit > Create MIDI Track from Flex Pitch Data` in the editor. Logic creates one MIDI region per audio region on that track, including the corrected pitches and lengths.
