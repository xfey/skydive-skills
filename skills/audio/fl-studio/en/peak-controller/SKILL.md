---
name: fl-studio-peak-controller
title: "Fruity Peak Controller modulation"
description: "Map audio peaks to control movement with bipolar depth, decay and optional LFO."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Fruity Peak Controller", "Peak follower", "Decay"]
sources:
  - title: "Image-Line · Fruity Peak Controller - Effect Generator"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Peak%20Controller.htm"
  - title: "Image-Line · Linking External Controllers"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/automation_linking.htm"
---

# Fruity Peak Controller modulation

1. In the Mixer (**F9**) insert Fruity Peak Controller on the trigger track. Place it after any processing whose effect on peaks should drive the modulation.

2. Right-click the destination knob > `Link to controller > Internal controller > Peak ctrl - Peak`. Accept. Choose Peak+LFO instead to add periodic motion.

3. BASE sets the resting position. VOL spans −200% to +200%. Set a high BASE with negative VOL to pull the target down when the source gets louder.

![Audio peaks → Detector · Positive VOL → Rise on attack · Negative VOL → Dip on attack](./assets/diagram.svg)

4. DECAY controls return to BASE. Increase it to bridge closely spaced peaks. TENSION bends the attack and return trajectory.

5. Leave Mute off for audible pass-through. Turn it on to silence the trigger downstream of this slot while its peak output continues controlling the destination.
