---
name: davinci-resolve-text-plus-follower
title: "Text+ Follower character delay and animation order"
description: "Sequence a single set of text keyframes across characters with fixed spacing or a fixed overall delay."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Text+", "Follower", "Modifiers", "Delay Type"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 2326–2327"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=2326"
---

# Text+ Follower character delay and animation order

Follower offsets the same animation for multiple characters. Spaces count as characters and can introduce pauses.

1. In Fusion (**Shift+5**), press **Shift+Space** → `Text+`. Enter text in Styled Text. Right-click inside the text field → `Follower`, then open `Inspector > Modifiers > Follower1`.

2. On the modifier’s Shading tab keyframe Opacity at **0** and then **1** six frames later. Add keys on the modifier itself so Follower has a change to sequence.

3. In `Timing` choose Range for all characters or drag-select a partial range in the viewer. Order controls direction, including Left to Right, Inside Out and Outside In.

![Four six-frame animations starting two frames apart](./assets/diagram.svg)

4. With left-to-right order and `Between Each Character`, the last start is **(count − 1) × delay** frames after the first. Four characters at two frames apart start at **0, 2, 4, 6**.

5. Use `Between First and Last Character` to keep the start spread fixed as text changes. Allow the final character its full animation length before the clip ends.
