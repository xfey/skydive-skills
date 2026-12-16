---
name: reaper-multi-item-midi
title: "Multi-item MIDI visibility and editability"
description: "Overlay reference notes, unlock several parts for editing and choose where new events land."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["MIDI Editor", "Track list", "Active item", "Event filter"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 266"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=266"
  - title: "Cockos · REAPER User Guide 7.86 · p. 265"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=265"
---

# Multi-item MIDI visibility and editability

1. In `Preferences > Editing Behavior > MIDI Editor` set `One MIDI editor per` to `Project` and choose `Open all selected MIDI items`. Select several MIDI items and double-click one to open the shared editor.

2. From the MIDI editor action list run `Contents: Show/hide track list`. Expand a track’s arrow to see its individual items.

3. Use the eye column to show a reference item and leave its padlock closed. Its notes are visible while edits remain restricted to unlocked material.

![Three levels of access](./assets/diagram.svg)

4. Click the padlock for each additional part to edit. Right-drag to select notes across editable parts and move or transpose the selection together.

5. Click the active column beside the color swatch. The green arrow identifies the one item that receives newly drawn events. Making it active also makes it visible and editable.

6. If an unlocked part appears empty, inspect the editor’s channel filter and `Show only events that pass filter`. Changing visibility alone cannot override an event filter.
