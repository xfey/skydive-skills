---
name: final-cut-pro-role-component-mix
title: "Process a role mix inside a compound clip"
description: "Apply one processor across clips with a shared audio role."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["role components", "compound clip", "submix"]
sources:
  - title: "Apple · Work with audio roles in compound clips"
    url: "https://support.apple.com/guide/final-cut-pro/work-with-audio-roles-in-compound-clips-ver2adbd7173/mac"
  - title: "Apple · Show audio components in audio lanes"
    url: "https://support.apple.com/guide/final-cut-pro/show-audio-components-in-audio-lanes-ver7b5986f35/mac"
  - title: "Apple · Add audio effects"
    url: "https://support.apple.com/guide/final-cut-pro/add-audio-effects-verb71ca88f/mac"
---

# Process a role mix inside a compound clip

A compound clip exposes role components that sum its internal clips by assignment.

1. Assign subroles to the individual inputs. Select the sequence and create a compound clip with **⌥G**.

2. Select the outer clip and open `Audio inspector > Audio Configuration > Show Components As`. Choose Roles for a combined dialogue mix or Subroles for separate microphones.

![Shared dialogue processing · Dialogue 1 / Dialogue 2 / Dialogue sum / Compressor](./assets/diagram.svg)

3. Expand components with **⌃⌥S**. Select the intended waveform and drag an audio effect from **⌘5** directly onto that component.

4. Adjust the component’s volume for a group trim. For a single input correction double-click the compound clip and edit its internal source before summing.
