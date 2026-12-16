---
name: powerpoint-animation-timing
title: "Animation Pane sequence, delay and duration"
description: "Stack effects on one object and calculate start times from preceding effects."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Animation Pane, With Previous, After Previous, Delay, Duration]
sources:
  - title: "Apply multiple animation effects to one object | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/apply-multiple-animation-effects-to-one-object"
  - title: "Animate text or objects | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/training/animate-text-or-objects"
---

# Animation Pane sequence, delay and duration

Open `Animations > Animation Pane`. Add an effect. On Mac select the object again and choose another gallery effect. On Windows use **Add Animation** to append without replacing.

1. Drag rows to reorder them. Select an effect and expand **Timing** on Mac (Windows row menu > **Timing**). **On Click** starts a new click group.

2. **With Previous** counts **Delay** from the preceding start. **After Previous** counts from its finish. **Duration** sets the running time independently.

![On Click · With Previous · After Previous](./assets/animation-timing.svg)

3. For A lasting 2 s, B with A delayed 0.5 s and lasting 1.5 s ends at 2 s. C after B with 0.5 s delay starts at 2.5 s.

4. In the Windows pane use **Show Advanced Timeline** where available. Moving a bar changes its start and dragging its trailing edge changes duration. Mac exposes numeric fields under **Timing**.
