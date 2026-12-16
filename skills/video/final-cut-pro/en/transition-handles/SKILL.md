---
name: final-cut-pro-transition-handles
title: "Transition overlap and trim handles"
description: "Change a transition’s duration, center or underlying source boundaries separately."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Cross Dissolve", "handles", "transition"]
sources:
  - title: "Apple · How transitions are created"
    url: "https://support.apple.com/guide/final-cut-pro/how-transitions-are-created-ver761c7150/mac"
  - title: "Apple · Add transitions and fades"
    url: "https://support.apple.com/guide/final-cut-pro/add-transitions-and-fades-ver761c7432/mac"
  - title: "Apple · Adjust transitions in the timeline"
    url: "https://support.apple.com/guide/final-cut-pro/adjust-transitions-in-the-timeline-vercf3c662c/mac"
---

# Transition overlap and trim handles

A centered transition draws extra tail frames from the outgoing clip and head frames from the incoming clip.

1. Select the cut and press **⌘T** for the default transition. Open Transitions with **⌃⌘5** to drag a different transition onto the cut.

2. A centered 20-frame dissolve normally needs 10 spare frames on each side. When handles run out, accepting an overlap can shorten the project.

![Twenty-frame overlap · Outgoing / Incoming / Cut](./assets/diagram.svg)

3. Select the transition and press **⌃D** to enter its duration. Drag the body to roll the transition while preserving length.

4. Zoom in with **⌘+**. Drag the upper-left trim icon to change the **incoming start**, the upper-right icon for the **outgoing end**.

5. These two trim icons preserve transition length but ripple the project. Double-click the edit to inspect unused frames in the Precision Editor.
