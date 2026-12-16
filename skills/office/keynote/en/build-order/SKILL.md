---
name: keynote-build-order
title: "Build Order timing, groups and delays"
description: "Anchor each effect to a click, transition, previous start or previous finish."
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Build Order", "With Build", "After Build", "Delay"]
sources:
  - title: "Change the order and timing of builds in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/change-build-order-and-timing-tan3ad5f8d82/mac"
  - title: "Animate objects on a slide in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/animate-objects-on-a-slide-tanf96d92cb6/16.0/mac/1.0"
---

# Build Order timing, groups and delays

Anchor each effect to a click, transition, previous start or previous finish.

1. Select the slide and click **Build Order** at the bottom of **Animate**. Click an object on the slide to highlight its rows in blue. Drag rows to reorder.

2. Select a row and open **Start**. **After Transition** cues the first build on slide entry. Each **On Click** row consumes a separate click.

3. **With Build [number]** starts alongside the previous build. It is unavailable when the two neighboring effects cannot run together.

![On Click — Separate cues · With Build — Same start · After Build — Finish + delay](./assets/diagram.svg)

4. **After Build [number]** waits for completion. A 1.2 s build followed by a 0.3 s **Delay** starts the next effect 1.5 s after the first began.

5. Drop one build onto another to group them for automatic succession. ⌘-click multiple rows to edit timing together.
