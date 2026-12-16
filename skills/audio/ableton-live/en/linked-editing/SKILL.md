---
name: ableton-live-linked-editing
title: "Linked-track edits for multi-mic recordings"
description: "Propagate cuts, take selections and fades across aligned tracks without summing their audio."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Link Tracks", "Comping", "Phase"]
sources:
  - title: "Ableton · Live 12 · Arrangement View"
    url: "https://www.ableton.com/en/live-manual/12/arrangement-view/#linked-track-editing"
  - title: "Ableton · Live 12 · Comping"
    url: "https://www.ableton.com/en/live-manual/12/comping/"
---

# Linked-track edits for multi-mic recordings

Link simultaneous recordings before comping to preserve microphone timing differences. Linking keeps existing offsets and cannot correct earlier misalignment.

1. In Arrangement select the track headers, right-click and choose `Link Tracks`. Chain icons identify the linked set.

2. Select time on one member. Split with **⌘E** (**Ctrl+E**) or move the selection to carry matching boundaries across members.

3. Show takes with **⌥⌘U** (**Ctrl+Alt+U**). Keep lane order consistent across microphones before copying a take range with **Enter**.

![Shared edit boundaries](./assets/diagram.svg)

4. Keep fade edges aligned across the linked clips. A cut that shifts only one microphone changes the phase relationship.

5. Choose `Unlink Tracks` on selected headers for independent edits. Linking itself creates no group bus.
