---
name: final-cut-pro-compound-parents
title: "Compound clip parents, instances and break apart"
description: "Choose the scope of nested edits and isolate a single instance."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Compound Clip", "parent clip", "Open Clip"]
sources:
  - title: "Apple · Create compound clips"
    url: "https://support.apple.com/guide/final-cut-pro/create-compound-clips-verca9e8d33/mac"
  - title: "Apple · Edit compound clips"
    url: "https://support.apple.com/guide/final-cut-pro/edit-compound-clips-verca9e8672/mac"
  - title: "Apple · Intro to compound clips"
    url: "https://support.apple.com/guide/final-cut-pro/intro-to-compound-clips-verbbd3496b/mac"
---

# Compound clip parents, instances and break apart

Internal edits propagate to children of a parent clip. An effect on the outer timeline clip belongs to that instance.

1. Select the timeline layers and press **⌥G**. Name the compound clip and choose an event for the browser parent.

2. Double-click the compound clip to open it. Edit its internal sequence. Use **⌘[** to return and **⌘]** to revisit the nested timeline.

![Editing inside a compound clip · Instance A / Instance B / Isolated C / Parent 1 / Parent 2](./assets/diagram.svg)

3. If new material extends past the outer boundary, extend that instance’s end in the parent timeline to expose the added frames.

4. For independent contents select an instance first and choose `Clip > Reference New Parent Clip`. Open that instance to edit its new parent.

5. Use **⇧⌘G** to break the selected instance into its component clips. Effects applied to the outer container no longer have that container to process.
