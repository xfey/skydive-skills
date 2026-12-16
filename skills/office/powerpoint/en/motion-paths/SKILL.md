---
name: powerpoint-motion-paths
title: "Motion path anchors, custom curves and reversal"
description: "Position path endpoints relative to an object’s center and join successive movements."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Motion Paths, Reverse Path Direction, Edit Points, Locked]
sources:
  - title: "Add a motion path animation effect | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/add-a-motion-path-animation-effect"
  - title: "Motion Path Animations: Lock and Unlock Paths for Motion Path Animations in PowerPoint - Presentations Glossary | Indezine"
    url: "https://presglossary.indezine.com/powerpoint-lock-unlock-motion-path-animations/"
---

# Motion path anchors, custom curves and reversal

Select the object. On Mac open `Animations > Path Animation` (Windows `Animations > Add Animation > Motion Paths`). Choose a line, arc or custom path.

1. For a custom curve, click each turn and double-click to finish. Right-click the path > **Edit Points** to bend segments. Drag the path itself to shift it as a unit.

2. The green marker sets the starting center and red marks the finish. Drag an endpoint to adjust distance. `Effect Options > Reverse Path Direction` swaps them.

![Start · Edit Points · End](./assets/motion-paths.svg)

3. On Windows **Effect Options > Locked** anchors the path to the slide when the object moves. **Unlocked** keeps the path relative to the object.

4. For a continuous second path, align its green start with the first red end and choose **After Previous**. Reduce **Smooth end** and **Smooth start** where available to avoid a pause at the join.
