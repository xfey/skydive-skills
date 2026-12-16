---
name: unreal-engine-montage-notifies
title: "Montage sections, playback slots and Notifies"
description: "Arrange reusable animation sections and distinguish instantaneous from timed events."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Anim Montage", "Sections", "Anim Notify", "Notify State"]
sources:
  - title: "Epic Games · Animation Montage Editor in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-montage-editor-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Animation Notifies in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-notifies-in-unreal-engine?application_version=5.6"
---

# Montage sections, playback slots and Notifies

**Content Browser → right-click Animation Sequence → Create → Create AnimMontage**

Arrange reusable animation sections and distinguish instantaneous from timed events.

- In the Montage editor drag compatible sequences onto a Slot track. Trim each segment and adjust Play Rate. Choose the slot consumed in AnimGraph.

- Right-click the section track → **New Montage Section**. Set next-section associations in **Montage Sections**. Linking back to the same section loops it.

- Use **Play Montage** on the skeletal mesh component. Starting Section selects the entry. Blend In and Blend Out determine transition time.

![Segments / Clips · Sections / Next · Notify State / Duration](./assets/controls.svg)

- Right-click a Notifies row → **Add Notify** for a single event. **Add Notify State** creates a bar with Begin, Tick and End. Drag its edges to set duration.

- Use **Montage Notify** or **Montage Notify Window** for Play Montage's On Notify Begin/End outputs. Ordinary Skeleton Notifies are handled in the Animation Blueprint.
