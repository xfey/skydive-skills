---
name: ableton-live-group-tracks
title: "Nested groups and submix routing"
description: "Build group buses, preserve custom outputs and distinguish folded membership from the audio path."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Group Tracks", "Submix", "Audio To"]
sources:
  - title: "Ableton · Live 12 · Mixing"
    url: "https://www.ableton.com/en/live-manual/12/mixing/#group-tracks"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
---

# Nested groups and submix routing

A Group Track can act as a submix bus or simply organize tracks. Its devices process only signals routed into the group.

1. Select track headers and press **⌘G** (**Ctrl+G**) or choose `Edit > Group Tracks`.

2. Tracks previously routed to Main feed the group. Existing custom destinations can remain outside it. Inspect `Audio To` on each member.

3. Group an existing group with other tracks to nest it. Route inner group to outer group for two stages of processing.

![Group membership and signal flow](./assets/diagram.svg)

4. Press **U** on a selected group to fold or unfold its members. A partly colored Solo button indicates a soloed member or nested group.

5. Use **⇧⌘G** (**Ctrl+Shift+G**) to ungroup. Move shared processing to another bus first if it must stay in the signal path.
