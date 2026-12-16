---
name: audition-auto-ducking
title: "Essential Sound auto-ducking envelopes"
description: "Generate music or ambience level changes from tagged trigger clips and update them after edits."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Ducking", "Essential Sound", "Reduce By", "Fades"]
sources:
  - title: "Understand editing audio and using essential sound panel | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/essential-sound-panel.html"
  - title: "Automate mixes with envelopes in Adobe Audition CC | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/automating-mixes-envelopes1.html"
---

# Essential Sound auto-ducking envelopes

The trigger type determines when to dip. The music or ambience clip carries the resulting level change.

1. Open `Window > Essential Sound`. Tag speech clips **Dialogue** and the clips to attenuate **Music** or **Ambience**. Select the latter group.

2. Enable **Ducking** and choose **Dialogue** in **Duck Against**. Include **SFX** only if those events should also lower the bed.

![Dialogue · Trigger interval · Reduce By · Depth of the dip · Fades · Longer transitions](./assets/diagram.svg)

3. Increase **Sensitivity** to include quieter triggers. Set **Reduce By** for depth. A 9 dB reduction moves a −12 dB level to −21 dB during the dip.

4. Adjust **Fades** to change entry and recovery speed. Short transitions track brief gaps closely. Longer transitions smooth closely spaced phrases.

5. **Monitor Clip Changes** updates the generated envelope after edits. With monitoring off, choose **Reanalyze Clips** to regenerate it after moving the trigger.
