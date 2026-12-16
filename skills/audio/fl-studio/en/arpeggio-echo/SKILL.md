---
name: fl-studio-arpeggio-echo
title: "Channel Arpeggiator and Echo Delay"
description: "Transform held notes into timed arpeggios or pitch-shifted note repeats before synthesis."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Arpeggiator", "Echo Delay", "Gate"]
sources:
  - title: "Image-Line · Miscellaneous channel settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_misc.htm"
  - title: "Image-Line · Channel Rack & Step Sequencer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/channelrack.htm"
---

# Channel Arpeggiator and Echo Delay

1. Click an instrument in the Channel Rack (**F6**) and open the wrench tab > `Arpeggiator`. Select a direction arrow to activate live note generation. Off restores direct playback.

2. Set Chord to Auto to cycle through held pitches. A named chord supplies intervals from each root. None steps in octaves as Range increases.

3. Right-click Time for synchronized intervals. Gate shortens each generated note while retaining the interval. Range counts octaves and Repeat repeats before advancing.

![Up → Range expands · Short gate → Same spacing · Echo feedback → Fading repeats](./assets/diagram.svg)

4. Under `Echo delay`, raise # ECH above zero and set Time in beats. Each repeat triggers another voice, so sustained patches can build up polyphony.

5. Center FEED keeps level constant. Turn left for decay or right for increasing velocity. Pitch offsets accumulate, so +10 cents yields +10, +20, +30 on successive echoes.

6. The original notes remain editable in the Piano Roll. Use a Mixer delay effect when repeats must preserve the rendered sound and its original attack.
