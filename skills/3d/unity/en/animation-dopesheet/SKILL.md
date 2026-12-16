---
name: unity-animation-dopesheet
title: "Animation Dopesheet recording and key timing"
description: "Record property changes, move synchronized keys and stretch a range without changing values."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Animation Window", "Dopesheet", "Record", "Preview"]
sources:
  - title: "Unity 6 · Animate a GameObject"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/animeditor-AnimatingAGameObject.html"
  - title: "Unity 6 · Key manipulation in Dopesheet mode"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/animeditor-AdvancedKeySelectionAndManipulation.html"
---

# Animation Dopesheet recording and key timing

**Window → Animation → Animation** · **⌘6** (Ctrl+6)

Record property changes, move synchronized keys and stretch a range without changing values.

- Select the scene object, then choose an editable clip from the clip list or click **Create** to save a new clip.

- In **Dopesheet** use **Add Property** to add channels. Expand Transform groups to reveal individual axes. The top summary row gathers simultaneous keys.

- **Preview** samples the clip as you scrub. **Record** writes supported Inspector and Scene changes at the playhead. Stop recording before unrelated adjustments.

![Record Property keys · Summary Move together · Retime Scale intervals](./assets/controls.svg)

- Move the playhead before changing the next pose. With recording off, use the diamond **Add Keyframe** on selected properties for a deliberate hold key.

- Drag a summary diamond to move all keys at that time. Box-select a smaller set to retime only selected channels.

- Drag the time-range handles of a multi-key selection to scale spacing. At **Samples** 30, a separation of 15 frames represents 0.5 s.
