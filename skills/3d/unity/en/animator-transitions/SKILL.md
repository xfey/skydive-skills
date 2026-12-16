---
name: unity-animator-transitions
title: "Animator conditions, Exit Time and interruptions"
description: "Gate transitions by normalized time and control which competing transition can interrupt a blend."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Animator", "Exit Time", "Interruption Source", "Conditions"]
sources:
  - title: "Unity 6 · Animation transitions"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-Transition.html"
  - title: "Unity 6 · Animator window"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/AnimatorWindow.html"
---

# Animator conditions, Exit Time and interruptions

**Window → Animation → Animator**

Gate transitions by normalized time and control which competing transition can interrupt a blend.

- Open an Animator Controller and drag clips onto the canvas to create states. Right-click a state and choose **Make Transition**, then click a destination. Select the arrow to edit its Inspector.

- Create a Float, Bool or Trigger in **Parameters**. Add tests under **Conditions**. All tests on one arrow must pass. Use separate arrows for alternatives.

- **Has Exit Time** gates evaluation. On a looping source 0.75 is reached each cycle, while 2.5 is checked once after two and a half cycles.

![Exit 0.75 Time gate · Duration Crossfade · Interrupt Queue order](./assets/controls.svg)

- Disable it for immediate parameter-driven changes. **Fixed Duration** expresses duration in seconds, otherwise it is a fraction of source duration. **Transition Offset** shifts destination phase.

- **Interruption Source** queues candidates from Current State, Next State or both in the chosen order. Any State candidates are considered first even with None.

- With **Ordered Interruption** enabled the scan stops at the active transition or the first valid candidate. Disable it to allow later valid candidates.
