---
name: reaper-pooled-midi
title: "Item groups and pooled MIDI sources"
description: "Link arrange edits with groups and propagate note changes through pooled copies."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Pooled MIDI", "Item grouping", "Unpool"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 125"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=125"
  - title: "REAPER Videos · Pooled MIDI Items"
    url: "https://www.reaper.fm/videos.php#ZljUFJYg8gk"
  - title: "Cockos · REAPER User Guide 7.86 · p. 133"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=133"
---

# Item groups and pooled MIDI sources

1. Select arrange items and press **G** for `Item grouping: Group items`. With `Enable item and track media/razor edit grouping` on, moving one keeps the members’ relative positions.

2. Press **U** to remove selected items from their group. Ordinary grouping does not share the MIDI events inside the items.

3. For a shared copy, **⇧⌥⌘-drag** (**Ctrl+Shift+Alt-drag**) a MIDI item in arrange view. Both items now refer to one MIDI source.

![Two kinds of link](./assets/diagram.svg)

4. Edit a note or controller in either copy. The event changes in both, while each item keeps its own position, trims and take settings.

5. For repeated paste operations open `Preferences > Media > MIDI` and enable `Pool MIDI source data when pasting or duplicating media items`.

6. To make a variation, select one copy and run `Item: Remove active take from MIDI source data pool (unpool)` from **?** > `Main` before editing its notes.
